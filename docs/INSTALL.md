# Install LIE_CRANE V2 on Android

> **Official Android APK:** [**Download LIE_CRANE V2.5.0**](https://github.com/liecranesupport-ai/LIE-CRANE-V2/releases/download/v2.5.0/2.5.0_liccon3.apk)  
> **Official release:** [LIE_CRANE V2.5.0 on GitHub](https://github.com/liecranesupport-ai/LIE-CRANE-V2/releases/tag/v2.5.0)

**Current public release:** V2.5.0 (`com.engm.liecrane.client`).  
**Minimum Android:** Android 7.0 (API 24), as indicated by the submitted APK.  
**Distribution status:** **Published.** Download `2.5.0_liccon3.apk` from the public GitHub release.  
**SHA-256:** `51ccd456394d99fc312d400de8a143958af35708666b2d7a69507d11cbad6839`

## Installation
1. Visit the official **Releases** page above.
2. Select the published V2.5.0 release and expand **Assets**.
3. Download the `.apk` asset.
4. Verify the SHA-256 against the value supplied on the same Release page.
5. Open the file and follow Android's prompts for permission to install from that browser or file manager, only if Android requires it.
6. After installation, open the application and complete the in-app customer/device access process.

**Do not** install APKs reuploaded by unknown third parties. The package is not distributed through Google Play.

## Installing or updating safely
- Android 8.0 and later: if prompted, allow installation from the specific browser or file manager under **Install unknown apps**, then turn that permission off after installation. Android 7 may use a global **Unknown sources** setting; disable it afterwards. Menu labels vary by device.
- Keep Google Play Protect enabled. If Android blocks the installation, do not bypass security checks; contact support.
- If an in-app update notice appears, follow the app's normal update flow. Alternatively, obtain the current APK from the official GitHub release, verify its checksum, and install over the existing application using Android's installer. The release notes state that V2.5.0 uses the same package and signing certificate as V2.2.4.
- Do not uninstall a licensed installation or clear app data to resolve an update error. Contact support first. A server connection is needed for access checks.
- On Windows, use `Get-FileHash .\2.5.0_liccon3.apk -Algorithm SHA256` in PowerShell and compare the result with the release SHA-256 (case-insensitive).
- If installation fails or the app cannot open, contact the [project Facebook page](https://www.facebook.com/profile.php?id=61595205793839) privately for installation assistance. Never post access codes, credentials, license keys or customer/device identifiers publicly.

## Verify the APK on your device

- Android: use a trusted checksum utility that computes hashes locally. Select the downloaded APK, choose SHA-256, and compare all 64 hexadecimal characters with the official release value (case-insensitive). Do not upload the APK to unknown checksum websites. Delete a mismatched copy.
- Windows: run the PowerShell command above from the download directory.
- macOS/Linux: use `shasum -a 256 2.5.0_liccon3.apk` or `sha256sum 2.5.0_liccon3.apk` where available.
- A matching file checksum verifies consistency with the published file, not a security certification. The signing certificate and private signing key are separate; the private key must never be shared.

## Troubleshooting installation and updates

| Symptom | Safe action |
| --- | --- |
| Download incomplete or checksum differs | Delete the downloaded copy and download again from the official release. |
| Permission to install requested | Allow only the browser or file manager you used, if required, then revoke the permission after installation. |
| App not installed / package conflicts | Check Android version, storage and package/signing compatibility. Keep the existing licensed installation; contact support before any removal. |
| Play Protect or system security block | Do not disable protection or bypass the block; contact support. |
| App installed but access check fails | Check internet connectivity and contact in-app support where available; do not clear data or assume the license is invalid. |

[Arabic installation instructions](https://liecranesupport-ai.github.io/LIE-CRANE-V2/ar/#install)

## Trial and license purchase
The app manages its own device, trial and license eligibility checks. A trial may be available to eligible new customers; trial duration and availability are controlled by the app's server.

For license purchase or renewal, open the **Renew / Buy License** section of the **Client Portal**. To discuss pricing, payment options, activation or a device change, contact the team through **Support & Contact** in the app. No external website purchase is necessary.

## Using the date selection
1. Enter your crane serial number. Leading zeros are preserved.
2. Set the calculation day, month and year.
3. Choose a date different from today when needed — for example, a historical date corresponding to the date shown on the crane.
4. Choose **Calculate LICCON 1 & 2** or **Calculate LICCON 3** and review the displayed result levels.

### Important
The user must be **authorized to access the relevant crane service functionality**. This app is independent, unaffiliated with Liebherr or other equipment manufacturers and does not replace approved service procedures, OEM documentation or lift-safety controls.

## Known installation questions

**Q: Do I have to buy a license from this GitHub page?**  
A: No. Access requests and purchase questions are handled within the app.

**Q: Can I run a calculation with a date different from today?**  
A: Yes; manual day/month/year selection is a core feature of the interface.

**Q: Can I use the app without internet?**  
A: Server access checks are part of the workflow. Do not assume offline access is supported.

**Q: Does the APK update a previous version automatically?**  
A: The APK must use a compatible signing identity and package name. Do not uninstall a working licensed installation just to test an unverified update.

**Q: Is the application officially supplied by Liebherr?**  
A: No. It is an independent third-party Android application.

## Check the publisher and file

The publisher lists `com.engm.liecrane.client` as the registered Android package. The SHA-256 above identifies the **2.5.0 APK file**. Each release has its own file checksum. If the value differs, discard that copy. Keep Play Protect enabled.

[Publisher registration details](https://liecranesupport-ai.github.io/LIE-CRANE-V2/#verification) · [Android developer verification](https://developer.android.com/developer-verification)
