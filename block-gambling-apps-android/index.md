> For the complete index of this site, see [llms.txt](https://trysilex.com/llms.txt). This page on the web: https://trysilex.com/block-gambling-apps-android/

# How to block gambling on Android

By [Kyrylo Lozovyi](https://trysilex.com/about/) · August 10, 2026 · Updated December 29, 2026

**Short answer:** Android has the best free gambling block of any phone platform and almost nobody uses it: **Settings → Network & internet → Private DNS → Private DNS provider hostname**, set to a filtering resolver such as `child.joindns4.eu`. That covers every app and every browser, on Wi-Fi and mobile data, in about two minutes, at no cost. Then layer a **PIN someone else keeps** (parental controls on Android 17, an app-limits PIN before that), a **bank gambling block**, and **self-exclusion**.

**Straight answer first:** Silex is on Android now, but you don't need it for anything on this page. It's the setup we'd give a friend on Android, and the free built-in option is better than most of the paid apps.

## 1. Private DNS: the two-minute one that covers everything

Android has supported encrypted DNS system-wide since Android 9. Point it at a resolver that filters gambling and those domains stop resolving in every app and every browser (sportsbook apps included), on Wi-Fi and on mobile data.

1. Open **Settings** → **Network & internet** (on Samsung: **Connections** → **More connection settings**).
2. Tap **Private DNS**.
3. Choose **Private DNS provider hostname**.
4. Enter a filtering resolver's hostname, then Save.

Resolvers that filter gambling:

| Hostname | What it filters | Cost |
|---|---|---|
| `child.joindns4.eu` | Gambling, adult content, violence, drugs and dangerous sites | Free, no account. Run by DNS4EU, meant for people in the EU |
| `<your-id>.dns.nextdns.io` | Whatever you switch on (gambling is a one-tap category) | Free tier, account needed, gives you logs and control |

**Still using `family.dns.mullvad.net`?** This page used to recommend it. Mullvad closed that service on 2 November 2026, and a phone still set to it can't open any site. Replace it with one of the addresses above. If you need your internet back first, choose **Automatic** in the same menu.

We tried DNS4EU's address on 29 December 2026. It blocked all 20 gambling sites we tested. **It also blocked 18 of 27 sites that help people stop**, among them Gamblers Anonymous, GamCare, GAMSTOP, Gamban and BetBlocker. Save the phone number of any helpline you use, and finish any self-exclusion sign-up, before you turn it on.

**Test it.** Open a browser you don't normally use and try a gambling site you actually used. It should fail to load, not just look odd. If it loads, check that a VPN isn't active. A VPN takes over DNS and silently overrides this setting.

**The catch:** it's a Settings toggle, so you can undo it in about a minute. That's still meaningful (most relapses are impulsive and a minute of friction stops a lot of them), but it is not a wall. Which is what the next steps are for.

## 2. Put a PIN on it that isn't yours

This is the step that turns a speed bump into something sturdier. Uninstall every betting app first. Then have a partner, a friend or someone in your family choose the PIN and keep it.

- **Android 17 and later: Parental controls.** Settings → **Parental controls** → **Set up Parental controls PIN**. **App store filters** → Google Play Store limits new installs by age rating, and Google requires real-money gambling apps to carry an [adults-only rating](https://support.google.com/googleplay/android-developer/answer/9877032). **App limits** blocks an app that's still on the phone. While the controls are on, adding users and resetting the phone ask for the PIN too. The recovery account can reset the PIN, so it should be theirs, not yours ([Google's steps](https://support.google.com/android/answer/16766047)).
- **Older Android: an App limits PIN.** Settings → **Digital Wellbeing** → **App limits** → **App limits PIN**. With a PIN someone else keeps, a limit of zero [blocks the app](https://support.google.com/android/answer/9346420). Without a PIN, app timers and Focus mode are trivially reversible.
- **Google Play's own content restrictions.** Play Store → your profile icon → **Settings** → **Family** → **Content restrictions**. An older Play PIN [can be reset](https://support.google.com/googleplay/answer/1075738) by clearing the Play Store's data, so treat it as friction.

**Not Family Link.** It gets recommended a lot, but Google describes it for children and teens, and [only under-18s need a parent's approval](https://support.google.com/families/answer/7106787) to stop it. It isn't built to hold between two adults.

Menus differ between phone makers, and none of these is documented to lock Private DNS itself.

## 3. Third-party blockers worth the money

| App | Price | Worth it for |
|---|---|---|
| **BetBlocker** | Free, no ads, run by a non-profit | A restriction period you set from 1 day to 5 years and cannot shorten once it starts: a real commitment device, given away |
| **Gamban** | £4.99/month or £29.99/year, 7-day trial | One subscription across Android, iOS, Windows and Mac, [or its alternatives](https://trysilex.com/gamban-alternatives/) |
| **GamBlock** | Paid, pricing not published on its homepage | Claims removal "cannot happen" on Android, including blocking factory resets. The heaviest lock, if the claims hold on your device |

Prices verified against each vendor's own site on 25 November 2026. [Full comparison →](https://trysilex.com/best-gambling-blocker-apps/)

## 4. The two layers that aren't on your phone at all

Same on every platform, and stronger than anything above:

1. [**Self-exclusion**](https://trysilex.com/self-exclusion-guide/): free, and you can't reverse it during a craving. GAMSTOP in the UK; state programme plus each operator in the US.
2. [**Bank gambling block**](https://trysilex.com/block-gambling-transactions-bank/): free, typically 48–72 hours to lift.

If you only have ten minutes today, do these two and come back to the phone settings afterwards.

## What doesn't work on Android

- **Uninstalling the apps alone.** The mobile site works, and reinstalling takes seconds.
- **Router or Wi-Fi filtering by itself.** Ends at your front door; mobile data walks straight past it.
- **A plain VPN.** Not a filter, and it can disable your Private DNS setting.
- **Blocking one browser.** Android will happily install another in twenty seconds.

## Then the part no blocker does

Every layer above buys you time during an urge, and urges pass in roughly 20 to 30 minutes whether or not you bet. What you do with those minutes is what decides whether this holds: [riding out an urge](https://trysilex.com/how-long-do-gambling-urges-last/), and [the wider plan](https://trysilex.com/how-to-stop-gambling/). Neither of those needs an iPhone or a subscription.

## Common questions

### What is the best free gambling blocker for Android?

Android's own Private DNS setting, pointed at a filtering resolver, blocks more than most paid apps do: every app and browser, on mobile data as well as Wi-Fi. For an app with a lockable commitment period, BetBlocker is free, run by a non-profit, and supports Android.

### Does Private DNS work on mobile data?

Yes. That's what makes it better than router-level or Wi-Fi-only blocking, which stops working the moment the phone leaves the house. Private DNS is a device setting and applies everywhere.

### Can I stop myself turning Private DNS off?

Not by itself. It's a Settings toggle, so it's a speed bump rather than a wall. A parental controls PIN that someone else keeps (Android 17 and later) can block apps and installs, but Google doesn't list Private DNS among the settings it locks. Family Link won't do it either: Google describes it for children and teens, and only under-18s need a parent's approval to stop it. Use a blocker that resists removal if you need one, and rely on the layers you can't undo at all: self-exclusion and a bank block.

### Does Silex work on Android?

Yes, on Android 8.0 and later, from Google Play. It sets up the Private DNS block from this page for you and adds a 90-day quit program, an urge button and a count of the money you keep; it is a paid app, bought once for lifetime access or by the week. If all you want is the block, the free setup on this page plus BetBlocker or Gamban does that job.

### Will a VPN block gambling sites on Android?

A standard VPN, no. It moves where your traffic exits, it doesn't filter it. Some privacy VPNs include a content-filtering DNS mode that does block gambling categories. Note that an active VPN can override your Private DNS setting, which is a common reason blocking silently stops working.

## If you need someone right now

- US: [1-800-MY-RESET](tel:18006973738) — National Problem Gambling Helpline — free, confidential, 24/7
- US: [988](tel:988) — Suicide & Crisis Lifeline — call or text if it feels like too much
- UK: [0808 8020 133](tel:08088020133) — National Gambling Helpline (GamCare) — free, confidential, 24/7
- UK: [116 123](tel:116123) — Samaritans
- Elsewhere: [findahelpline.com](https://findahelpline.com) — Crisis lines for your country
