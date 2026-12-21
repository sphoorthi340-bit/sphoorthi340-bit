# Field radio artwork

The owner-supplied concept master lives once at `../assets/field-radio.png`.
It is an illustration, not hardware evidence. All text stays in the original master.

Install Pillow 10+ and run `python tools/export_field_radio.py` from the repository root.
The source uses relative paths, a stable 256-color palette, 48 frames at 100 ms,
1086 × 362 output, cropped GIF differences, and no loop extension (single play).
The storyboard follows the external route to a relay, pauses at failure, then
traces an alternate contour branch and OLED route with a final acknowledgement.
The hidden span behind the device is intentionally not drawn. This is an
illustrative sequence, not a simulation, automatic recovery or RF timing evidence.

GitHub has no reliable image replay control. Reload to replay, or use the static
poster link. A `picture` reduced-motion source requests the static poster; the
visible static link remains available when a renderer strips media preferences.
The native portfolio version uses its own aligned SVG/CSS overlay, plays once,
and has a keyboard-accessible replay control. Its no-JS/reduced-motion state is static.
