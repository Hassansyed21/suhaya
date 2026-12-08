# Suhaya Mobile — Flutter preview

Patient-facing Android and iOS application scaffold.

## Run

Install Flutter stable (3.27 or newer), then:

```powershell
cd apps/mobile
flutter pub get
flutter run
```

Build Android APK:

```powershell
flutter build apk --release
```

Build iOS (on macOS with Xcode):

```bash
flutter build ios --release
```

## Current preview

- Five-tab patient experience: Home, Journey, Learn, Records, Profile.
- Warm sage/ivory/terracotta palette and editorial typography.
- Sample pregnancy journey, timeline, daily checklist and preview content.
- In-memory reminder interaction.
- Synthetic sample profile only.

## Not yet connected

Authentication/OTP, API token handling, PostgreSQL-backed profile and pregnancy data, private record uploads, notification delivery, reviewed clinical content, and complete multilingual UI are not connected. Do not enter real patient information. Mobile must not be released to real patients until the backend identity provider, secure storage, API integration, privacy review and clinical governance are completed.


## API client integration boundary

A typed transport client is available at `lib/services/api_client.dart`. Supply a fresh verified access token through its `AccessTokenProvider`; the client does not persist tokens. The selected identity SDK and secure session lifecycle still need to be integrated before enabling real patient sign-in.
