<div align="center">

<h1>Discord Notify</h1>

[![release](https://img.shields.io/pypi/v/aa-discordnotify?label=release)](https://pypi.org/project/aa-discordnotify/)
[![python](https://img.shields.io/pypi/pyversions/aa-discordnotify)](https://pypi.org/project/aa-discordnotify/)
[![alliance auth](https://img.shields.io/badge/alliance_auth-4.x_%7C_5.x-blue)](https://gitlab.com/allianceauth/allianceauth)
[![CI/CD](https://github.com/AllianceAuth-Apps/aa-discordnotify/actions/workflows/ci-cd.yaml/badge.svg)](https://github.com/AllianceAuth-Apps/aa-discordnotify/actions/workflows/ci-cd.yaml)
[![codecov](https://codecov.io/github/AllianceAuth-Apps/aa-discordnotify/graph/badge.svg?token=Uyj2j2o0vJ)](https://codecov.io/github/AllianceAuth-Apps/aa-discordnotify)

Forward Auth notifications to your users as direct messages on Discord.<br>
Built for Alliance Auth.

**[Installation](#installation)** · **[Settings](#settings)** · **[Discord](https://discord.gg/zmh52wnfvM)**

<img src="https://raw.githubusercontent.com/AllianceAuth-Apps/aa-discordnotify/main/assets/discord_notification.png" alt="Alliance Auth notification forwarded by Discord Notify on Discord">
<br><br>

</div>

## Features

- **Direct messages**: Users get their Auth notifications as direct messages on Discord, shortly after they are created
- **Works with all apps**: Forwards the notifications of Alliance Auth and all installed apps, with no extra setup
- **Colored by level**: See at a glance how important a notification is, e.g. blue for info and red for danger
- **Marked as read**: Forwarded notifications are marked as read on Auth, so users don't have to read them twice. You can turn this off.
- **Customizable recipients**: Forward notifications to all users, or just to superusers, e.g. to keep track of errors

> [!NOTE]
> Discord Notify is an app for [Alliance Auth](https://gitlab.com/allianceauth/allianceauth), the popular community platform for managing EVE Online groups. You need a running Alliance Auth installation to use it.

### Limitations

- **Discord Proxy required**: Notifications can only be sent through [Discord Proxy](https://github.com/AllianceAuth-Apps/discordproxy), not through other bots like [AA-Discordbot](https://github.com/Solar-Helix-Independent-Transport/allianceauth-discordbot). You can run both alongside each other.
- **Reachable users only**: Users only get notifications if they have activated the Discord service on Auth and allow direct messages from your Discord bot.

## Installation

### Step 1 - Check prerequisites

Please make sure you have the following before continuing:

- The [Discord service](https://allianceauth.readthedocs.io/en/latest/features/services/discord.html) is installed and set up in Alliance Auth
- [Discord Proxy](https://github.com/AllianceAuth-Apps/discordproxy) 1.6 or newer is up and running on your system

### Step 2 - Install app

Make sure you are in the virtual environment (venv) of your Alliance Auth installation. Then install the newest release from PyPI:

```bash
pip install aa-discordnotify
```

### Step 3 - Configure settings

Add `'discordnotify'` to `INSTALLED_APPS` in your `local.py`.

If you run Auth with Docker, also set `DISCORDPROXY_HOST` to the name of your Discord Proxy container, for example:

```python
DISCORDPROXY_HOST = "allianceauth_discordproxy"
```

You can add additional settings if you want to change any defaults. See [Settings](#settings) for the full list.

### Step 4 - Finalize installation

Copy static files:

```bash
python manage.py collectstatic --noinput
```

Restart your supervisor services for Auth.

### Step 5 - Send a test notification

To check that everything works, log in to Auth and open the page `/discordnotify/test` on your Auth site, for example:

```text
https://auth.example.com/discordnotify/test
```

You should then receive a test notification on Discord.

Congratulations! You are now ready to use Discord Notify!

## Updating

```bash
pip install -U aa-discordnotify

python manage.py collectstatic --noinput
```

Finally restart your AA supervisor services.

## Settings

Here is a list of available settings for this app. They can be configured by adding them to your AA settings file (`local.py`).

Note that all settings are optional and the app will use the documented default settings if they are not used.

Name | Description | Default
-- | -- | --
`DISCORDNOTIFY_ENABLED` | Whether notifications are forwarded. Set to `False` to turn off the app temporarily. | `True`
`DISCORDNOTIFY_MARK_AS_VIEWED` | Whether notifications are marked as read on Auth once they have been sent to Discord. | `True`
`DISCORDNOTIFY_SUPERUSER_ONLY` | Whether only superusers get their notifications forwarded. | `False`
`DISCORDPROXY_HOST` | Hostname used to communicate with Discord Proxy. | `"localhost"`
`DISCORDPROXY_PORT` | Port used to communicate with Discord Proxy. | `50051`

## Support & Contribution

For bugs and feature requests, please open an [issue](https://github.com/AllianceAuth-Apps/aa-discordnotify/issues). For questions, join our [Discord](https://discord.gg/zmh52wnfvM) server.

Contributions are welcome! Please discuss your idea on Discord first.

## Credits

"EVE", "EVE Online", "CCP", and all related logos and images are trademarks or registered trademarks of CCP hf.
