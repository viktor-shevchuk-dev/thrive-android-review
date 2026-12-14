using System;
using System.Runtime.InteropServices;
using Godot;

public partial class RuntimeProbe : Label
{
    public override void _Ready()
    {
        Text = $"{OS.GetName()} {RuntimeInformation.ProcessArchitecture} " +
            $"{RuntimeInformation.FrameworkDescription} pageSize={System.Environment.SystemPageSize}";
        GD.Print($"THRIVE_RUNTIME_PROBE {Text}");
    }
}
