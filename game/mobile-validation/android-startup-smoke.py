#!/usr/bin/env python3
import argparse
import json
from pathlib import Path
import subprocess
import time


PACKAGE = 'org.example.thrivevalidation'
LAUNCHER = f'{PACKAGE}/com.godot.game.GodotAppLauncher'
REQUIRED_LOGS = (
    'Loaded native Thrive library version 26',
    'Thrive extension load succeeded, version: 10',
    'News feed is disabled with a command line option',
    'Thrive Startup Succeeded',
)
STARTUP_ERRORS = (
    'Beginning Thrive news feed fetch',
    'Not supported by this display server',
    'An Unhandled Error Happened',
    'FATAL EXCEPTION',
    'Fatal signal',
    'We started in safe mode',
)


def run(command: list[str], *, timeout: int = 20, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(command, capture_output=True, timeout=timeout, check=check)


def device_command(adb: list[str], serial: str | None) -> list[str]:
    if serial:
        return [*adb, '-s', serial]
    lines = run([*adb, 'devices']).stdout.decode().splitlines()[1:]
    ready = [fields[0] for line in lines if len(fields := line.split()) >= 2 and fields[1] == 'device']
    if len(ready) == 1:
        return [*adb, '-s', ready[0]]
    raise RuntimeError(f'Expected one authorized ADB target, found {len(ready)}. Select a target with --serial.')


def wait_for_boot(adb: list[str], timeout: int) -> None:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if run([*adb, 'shell', 'getprop', 'sys.boot_completed']).stdout.strip() == b'1':
            return
        time.sleep(2)
    raise RuntimeError(f'Android did not finish booting within {timeout}s.')


def startup_log(adb: list[str], timeout: int, output: Path) -> None:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        pid = run([*adb, 'shell', 'pidof', PACKAGE], check=False).stdout.decode().split()
        if pid:
            log = run([*adb, 'logcat', '-d', f'--pid={pid[0]}']).stdout.decode(errors='replace')
            output.write_text(log)
            if errors := [message for message in STARTUP_ERRORS if message in log]:
                raise RuntimeError(f'{output.name} contains a startup error: {errors[0]}')
            if all(required in log for required in REQUIRED_LOGS):
                time.sleep(3)
                log = run([*adb, 'logcat', '-d', f'--pid={pid[0]}']).stdout.decode(errors='replace')
                output.write_text(log)
                if errors := [message for message in STARTUP_ERRORS if message in log]:
                    raise RuntimeError(f'{output.name} contains a startup error: {errors[0]}')
                if pid != run([*adb, 'shell', 'pidof', PACKAGE], check=False).stdout.decode().split():
                    raise RuntimeError(f'Thrive stopped or restarted after reaching the menu. See {output}')
                return
        time.sleep(1)
    raise RuntimeError(f'Thrive did not log all startup milestones within {timeout}s. See {output}')


def main() -> None:
    parser = argparse.ArgumentParser(description='Install the Thrive validation APK and check three cold starts.')
    parser.add_argument('apk', type=Path, nargs='?', help='Path to the updated debug APK')
    parser.add_argument('--adb', default='adb')
    parser.add_argument('--serial')
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--timeout', type=int, default=90)
    args = parser.parse_args()
    if args.timeout < 1:
        parser.error('--timeout must be positive')
    apk = args.apk.resolve(strict=True) if args.apk else None
    adb = device_command([args.adb], args.serial)
    if run([*adb, 'get-state']).stdout.strip() != b'device':
        raise RuntimeError('The selected ADB target is unavailable.')
    wait_for_boot(adb, args.timeout)

    args.output.mkdir(parents=True, exist_ok=False)
    properties = {
        'android': 'ro.build.version.release',
        'model': 'ro.product.model',
        'abis': 'ro.product.cpu.abilist',
    }
    metadata = {name: run([*adb, 'shell', 'getprop', key]).stdout.decode().strip()
                for name, key in properties.items()}
    page_size = run([*adb, 'shell', 'getconf', 'PAGE_SIZE'], check=False).stdout.decode().strip()
    metadata['page_size'] = page_size if page_size.isdecimal() else 'unreported'
    (args.output / 'device.json').write_text(json.dumps(metadata, indent=2) + '\n')
    print(json.dumps(metadata), flush=True)

    if apk is not None:
        install = run([*adb, 'install', '-r', '-t', str(apk)], timeout=360)
        (args.output / 'install.txt').write_bytes(install.stdout + install.stderr)
        if b'Success' not in install.stdout:
            raise RuntimeError('ADB did not confirm APK installation.')
    elif b'package:' not in run([*adb, 'shell', 'pm', 'path', PACKAGE]).stdout:
        raise RuntimeError('Install the updated APK or pass the APK path.')
    for number in range(1, 4):
        run([*adb, 'shell', 'am', 'force-stop', PACKAGE])
        launch = run([*adb, 'shell', 'am', 'start', '-W', '-n', LAUNCHER], timeout=args.timeout)
        (args.output / f'launch-{number}.txt').write_bytes(launch.stdout + launch.stderr)
        startup_log(adb, args.timeout, args.output / f'startup-{number}.log')
        screenshot = run([*adb, 'exec-out', 'screencap', '-p']).stdout
        if not screenshot.startswith(b'\x89PNG\r\n\x1a\n'):
            raise RuntimeError('The device did not return a PNG screenshot.')
        (args.output / f'menu-{number}.png').write_bytes(screenshot)
        print(f'Cold start {number}/3 passed', flush=True)


if __name__ == '__main__':
    try:
        main()
    except (OSError, RuntimeError, subprocess.SubprocessError) as error:
        details = getattr(error, 'stderr', b'') or b''
        raise SystemExit(f'Android smoke check stopped: {error}\n{details.decode(errors="replace").strip()}') from error
