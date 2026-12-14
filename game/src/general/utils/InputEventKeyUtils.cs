using Godot;

public static class InputEventKeyUtils
{
    private static bool checkedKeyboardTranslationAccess;
    private static bool canUsePhysicalConversion;

    private static bool printedWarning;

    /// <summary>
    ///   Gets the key code or label for a key based on what type it is
    /// </summary>
    /// <param name="key">The key to get the code for</param>
    /// <returns>The code or label whichever is actually used for this key</returns>
    public static Key KeyCodeOrLabel(this InputEventKey key)
    {
        if (key.KeyLabel != Key.None)
        {
            return key.KeyLabel;
        }

        if (key.PhysicalKeycode != Key.None)
        {
            return ConvertPhysicalKeycode(key.PhysicalKeycode);
        }

        return key.Keycode;
    }

    public static Key ConvertPhysicalKeycode(Key physicalKeycode)
    {
        if (CanGetKeyLabelFromPhysical())
        {
            return DisplayServer.KeyboardGetLabelFromPhysical(physicalKeycode);
        }

        if (!CanUseKeyCodeConversion())
        {
            if (!printedWarning)
            {
                GD.Print("Using physical key labels on this display server");
                printedWarning = true;
            }

            return physicalKeycode;
        }

        return DisplayServer.KeyboardGetKeycodeFromPhysical(physicalKeycode);
    }

    private static bool CanGetKeyLabelFromPhysical()
    {
        // TODO: this could additionally be a user-definable setting if we need to support users who some reason have
        // problems with the key label approach

        return CanUseKeyCodeConversion();
    }

    private static bool CanUseKeyCodeConversion()
    {
        if (!checkedKeyboardTranslationAccess)
        {
            var serverName = DisplayServer.GetName();

            // Android supports keyboard input but does not implement the layout lookup.
            canUsePhysicalConversion = !FeatureInformation.IsAndroid() && serverName != "headless" &&
                serverName != "web";
            checkedKeyboardTranslationAccess = true;
        }

        return canUsePhysicalConversion;
    }
}
