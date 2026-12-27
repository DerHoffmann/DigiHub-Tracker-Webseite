# DigiHub Tracker – Manual / Handbuch

**[English](#english) · [Deutsch](#deutsch)**

---

<a id="english"></a>

## English

DigiHub Tracker connects microphones with cameras and video mixers: when somebody speaks, the right camera moves to its preset and, if you want, vMix or an ATEM switches to it.

This manual follows the menu of the program. The first three chapters are enough to get going. In the program, a click on the **?** next to a setting explains what it does.

### Contents

- **[Getting started](#getting-started)**: [Requirements](#requirements) · [Installation](#installation) · [Setting up the first room](#setting-up-the-first-room) · [Window, background and autostart](#window-background-and-autostart)
- **[Daily use](#daily-use)**: [Overview](#overview) · [Room live](#room-live) · [Schedule](#schedule) · [Statistics](#statistics)
- **[Setting up a room](#setting-up-a-room)**: [Zones](#zones) · [Cameras](#cameras) · [Microphones](#microphones) · [Dante](#dante) · [Triangulation](#triangulation) · [Auto Tracking](#auto-tracking)
- **[Video mixers and lighting](#video-mixers-and-lighting)**: [vMix](#vmix) · [PiP & Logo](#pip--logo) · [ATEM](#atem) · [Art-Net](#art-net)
- **[Access and remote control](#access-and-remote-control)**: [Web interface](#web-interface) · [Stream Deck, Companion, Q-SYS and Crestron](#stream-deck-companion-q-sys-and-crestron) · [Remote MIDI](#remote-midi) · [API control](#api-control)
- **[System](#system)**: [Network scan](#network-scan) · [Backup](#backup) · [Updates](#updates) · [Log and debug](#log-and-debug) · [Admin area](#admin-area)
- **[Reference](#reference)**: [How tracking works](#how-tracking-works) · [Command line](#command-line) · [Terminal UI](#terminal-ui) · [Files and folders](#files-and-folders) · [Settings in room.json](#settings-in-roomjson) · [Troubleshooting](#troubleshooting)

### Getting started

#### Requirements

- **PC:** Windows 10 or 11 (64-bit), recommended. Linux and macOS work too. With [Auto Tracking](#auto-tracking), the PC needs at least 6 processor cores (guideline).
- **Network:** the PC must be able to reach the microphones, cameras and mixers. If a device is in another network, **Check route** helps (see [Log and debug](#log-and-debug)).
- **Microphones**, one or several kinds: Sennheiser TCC2 or TCC M, Shure MXA920 / MXA925 / MXA901, Dante, the audio of an ATEM, or ordinary microphones (triangulation).
- **Cameras:** BirdDog, VISCA over IP, ONVIF, Hikvision or vMix PTZ. On VISCA cameras, **VISCA over IP** must be switched on in the camera.
- **vMix** (optional): the **Web Controller** must be on (default port 8088). vMix PTZ needs the 4K or Pro edition.
- **ATEM** (optional): reachable in the same network. USB is not needed.

#### Installation

**Windows:** run `DigihubTracker_Setup_<version>.exe` with administrator rights. The setup

- installs to `C:\Program Files\DigihubTracker`,
- asks whether to add the **Remote Midi Tool** (optional, downloaded from GitHub; not asked if it is already installed),
- downloads and installs the **NDI 6 Runtime** if it is missing (can be unticked),
- creates Start menu entries: **DigihubTracker**, **Status of all rooms**, **Terminal UI**, **Check for updates**, **Manual** and an uninstall entry,
- can create a desktop shortcut and start rooms at Windows logon if you want.

If the program is already installed, the setup asks: **Repair / update** (default) or **Reinstall** (deletes the program folder first). Rooms, calibration and settings are kept in both cases.

**Linux:** unpack `DigihubTracker_<version>_linux.tar.gz` and run `./install.sh`. The program goes to `~/.local/bin` and into the applications menu. It needs:

```bash
sudo apt install gir1.2-gtk-3.0 gir1.2-webkit2-4.1 libportaudio2
```

`./install.sh --remove` removes it again, your data stays. Without a desktop or without GTK the terminal UI starts.

**macOS:** unpack `DigihubTracker_<version>_mac_<arch>.tar.gz` (`arm64` for Apple Silicon, `x86_64` for Intel). On the first start, right-click → **Open** to allow it. Auto Tracking is not available on Intel Macs.

**Uninstalling (Windows):** through Settings → Apps or the Start menu. Rooms and settings stay unless you tick **Also delete rooms, calibration and settings**.

#### Setting up the first room

1. Start **DigihubTracker**. If the program asks for the data folder on the first start, the default is fine.
2. Click **+ Create room** and enter a name (letters, digits, `_` and `-`).
3. The program guides you through the steps, with **Next** in the hint bar:
   1. **Zone layout:** how many places should there be where somebody speaks?
   2. Add **microphones**, easiest with the network search.
   3. Add **cameras** and save their presets.
   4. **Measure the zones:** stand at each place, speak, choose camera and preset.
4. Start the room with **Start**. Speak at different places and watch the page **Room live**.
5. If everything works, you can add [vMix](#vmix) or the [ATEM](#atem).

A room with ceiling microphones is **ready** when zones, cameras, microphones, all measurements and all presets are there. If something is missing, the room card says so. With [Dante](#dante) or [ATEM](#atem) as the source, cameras and assigned channels are enough.

> **Tip:** Open the web interface on your phone for measuring. You can then stay at the spot and tap **Measure** there.

#### Window, background and autostart

**Display size:** the button "Aa" at the top next to DE/EN opens a slider from 80 to 150 %. It exists only in the program window and is remembered; in the web browser, use the browser's own zoom.

- **Unsaved changes:** if you leave a page or switch the room without saving, the program asks: stay, discard, or save and continue. When you close the program window, it does not ask, so save first.
- **Closing the window** while rooms are running: the program asks whether to stop the rooms or keep them running in the background.
- **Minimizing** goes to the taskbar. If you prefer the tray next to the clock, switch it on in the right-click menu of the icon there.
- **Start with Windows:** switch it on in the [Terminal UI](#terminal-ui) under Options → **Start with Windows**. After sign-in, the rooms with autostart and the web interface then start by themselves. During installation, the setup offers an autostart for the rooms only.
- **Watchdog:** if a running room crashes, the program restarts it. After too many crashes in 10 minutes (default 5) it gives up and reports it.
- A camera may be in several rooms. A room does not start, however, while another running room uses the same camera.
- **Language:** German or English, switchable at the top.

### Daily use

#### Overview

All rooms as tiles: running or stopped, who is speaking, state of the devices, warnings and the next schedule entry. **Start** and **Stop** are right on the tile; a click on the tile opens **Room live**.

- **Room not ready:** the tile lists what is still missing before it can start. A click on it opens the right page.
- **Delete a room:** 🗑 on the tile, then type the room name. The room goes to the folder `rooms_geloescht` and can be restored from there.
- **Tablet view:** large buttons without a menu. Also directly through the address with `#tablet` at the end.
  - **One room:** live picture, zones, **Automatic**, scenes, start/stop. A room operator lands here directly. With several rooms, press **Picture and zones** on the tile; **All rooms** leads back.
  - **Hold a zone:** press the zone. It stays held until you press **Automatic**.
  - **Picture:** with **Picture follows** it shows the camera that is live in vMix, otherwise the camera of the held or detected zone. A camera button only changes the picture on the tablet, nothing goes live. The camera needs a preview (NDI, stream, ONVIF or Hikvision).
  - **Start/Stop:** for technicians and room operators, not for the general operator.
- **Bar at the top:** shows what matters for the selected room. Green means fine, red means a problem. A click shows every warning with a hint what to check.

#### Room live

The floor plan shows zones, cameras and microphones. A glowing dot shows roughly where somebody is speaking. Cameras on Program are red, in preview green.

| Control | Effect |
|---|---|
| **Scene** | Choose a ready-made mode, for example "Talk" or "Break". |
| **Hold zone** | Switches to the zone at once and stays there until **Release** or until the time is up. |
| **Test mode** | The tracker detects everything but puts nothing live, only into the vMix preview. Ends by itself after 60 minutes, **+30 min** extends it. |

**Edit floor plan:** zones, cameras and microphones can be moved, microphones also rotated. You can use your own picture as background (PNG, JPG, WebP). Rotating only changes the display. The blue dot on the dashed circle changes the radius of a zone.

> If a ceiling microphone is really turned or moved after measuring, all zones must be measured again.

#### Schedule

The schedule starts and stops rooms by time, for all rooms on one page. There is a month, week and day view.

**Add an entry:** **+ Entry** or click a day. Then set rooms, weekdays or a date, and the time.

- **Wake up cameras beforehand:** 3 minutes earlier, cameras are woken from standby. This works with BirdDog and other VISCA cameras as long as they have power.
- **At the start:** start the room and, per room if you want, move to a preset and switch on [Auto Tracking](#auto-tracking).
- **At the end:** stop everything and, if you want, move the cameras to their home position.

**Good to know**

- An entry acts once at its start and once at its end. If you stop the room in between, it stays off until the next entry.
- If the start fails, the program keeps trying for about 10 minutes and shows the reason.
- **Days off:** nothing begins on these days. To skip a single entry, click it.
- **Pause** halts the whole schedule; running rooms keep running.
- The PC must be on and not asleep, and the program must be running. In the background is enough.
- **Correct time:** the schedule asks a time server at the start and then every hour. If the PC clock is wrong, it still switches at the right time and shows a warning. It does not change the PC clock by itself.
- **Sync PC clock:** the button at the bottom of the page sets the clock of the PC from the time server. Windows asks for admin rights, so press it directly at the PC.
- **No internet?** Enter the time server of your IT under **Time server** at the bottom of the page (NTP, UDP port 123). Without an answer the PC clock applies. If that is obviously wrong, the schedule waits.
- Operators can see the schedule, only technicians can change it.

##### iCal: start rooms from a calendar

The schedule can read entries from any calendar that offers a secret iCal link.

1. Open **Schedule → iCal** and paste the link.
2. For each room, enter the text that must be in the calendar entry, for example `Seminar room 1 with cameras`. Separate several texts with commas. Empty means: this room never starts via iCal.
3. **Save.** Below you see which entries of the next 4 weeks start a room.

If the text is in the title, description or location, the room starts at the beginning and stops at the end. Upper and lower case, spaces and hyphens do not matter. **More…** holds the options of each room: wake cameras, Auto Tracking, preset and colour.

- **What is taken over:** only the title, the time and your trigger text, and only from entries that contain one of your texts. Other entries, descriptions, locations and participants are neither stored nor shown.
- The calendar is loaded every 5 minutes. Without internet the last state stays valid.
- All-day entries and entries longer than 2 days start nothing.
- Calendar entries carry the mark *iCal*. You can skip and extend them in the tracker, but change them only in the calendar.

> **Tip:** Use a separate calendar just for the tracker. Anyone who can write to it can start rooms.

**Nextcloud:** the CalDAV addresses from the settings do not work because they need a login. This is how to get the right link (German Nextcloud labels in brackets):

1. In Nextcloud, create a separate calendar on the left, for example "Tracker".
2. Click the pencil or share symbol next to it, then the **+** at the share link (**Link teilen**).
3. Click the three dots next to it and copy the subscription link (**Abonnement-Link kopieren**).

The link looks like this: `webcal://cloud.example.com/remote.php/dav/public-calendars/XXXXXXXX?export`. If you only get a link with `/apps/calendar/p/XXXXXXXX`, that is the web page; put its code into the address above. Do not pass the link on: it lets anyone read all entries of this calendar.

#### Statistics

**Speaking time** shows who spoke when and for how long, with a timeline per day. Each source counts on its own:

| Source | What is counted |
|---|---|
| Ceiling microphones | Zone in which the microphone locates the speaker |
| Triangulation | Zone estimated from the levels of several microphones |
| Dante, ATEM audio | Channel somebody speaks on, even without a camera |

If several sources hear the same speaker, the total counts the time only once. "On air" shows what was really live. The simulation is never counted. The data is kept for 120 days and can be downloaded as CSV for Excel.

Technicians can switch to **Technical** at the top (today, last 7 or 30 days):

| Section | What it shows |
|---|---|
| At a glance | Number of problems, response from speaking to the switched picture, number of switches, running time |
| Devices | Response time, missing answers, outages and moves per device. If the response time rises over the days, check cable, network and device. |
| Problems | Every warning with start and duration |
| Restless zones | Between which zones the picture jumped and came back within 10 seconds. If it is often the same two, measure them again or set a minimum time. |

Problems and device values are recorded from version 1.62.0 on. Test mode, held zones and pauses do not count towards the response. Dante, ATEM audio and triangulation are included from version 1.62.3 on.

### Setting up a room

#### Zones

A zone is a place in the room where somebody speaks. Each zone has cameras with a preset. There is **one** save for the whole page: the bar at the bottom appears as soon as something is changed.

**Zone layout:** 4 zones (corners), 5 (corners + center), 6, 7 or your own number from 2 to 12. A different number deletes the measurements; `calib.json.bak` is written first.

**Measuring**

1. Stand at the place and press **Measure**.
2. Keep speaking evenly at normal volume (default 8 seconds).
3. Look at the result. If it says "unsteady" or "no data", better measure again.
4. **Apply measurement**, then use **+ Camera** to set camera, preset and outputs.

Stop the room first, otherwise the cameras move while you measure. **Trigger now** tries a zone out and really cuts.

**Values per zone**

| Value | Meaning |
|---|---|
| **Radius** | How far somebody may be from the measured place. Calculated when measuring. |
| **Minimum time** | The zone stays on screen at least this long. Good for the main speaker. |
| **Priority** | 0 to 10. A higher zone takes over at once. Example: host 10, audience 0. |
| **Minimum level** | Anything quieter is ignored, such as coughing or chairs. |
| **Outputs** | empty = default from the vMix section, `1` = Program, `3+4` = Mix 3 and 4, `-` = do not switch. |

**Scenes:** modes for the room. **Automatic** follows the chosen zones, **Fixed zone** always shows the same one, **Pause** switches nothing. Without **switch vMix** only the cameras move. If PiP is set up, each scene also decides whether the **small picture** in the presentation is switched on, switched off or left unchanged. **Normal** undoes the switching off of the scene before it. In test mode a scene does not change the small picture.

**When silent:** if nobody speaks for a while (10 seconds to 1 hour), a camera moves to a preset, usually a wide shot. **Suggest** finds a fitting silence threshold.

**When several talk:** if several people talk at once or in quick alternation, the tracker shows a wide shot until one person speaks alone again. Off by default.

**Tracking:** lock time after a switch, stable polls, poll interval and measuring time. **TCC2 elevation** only matters if somebody stands right below a microphone; "Automatic" usually fits.

#### Cameras

**Adding:** **NDI search** or **+ Camera by hand** with the IP address. For NDI cameras the program remembers the name and finds them again even after a new IP address.

**Connection type**

| Type | Default port | For |
|---|---|---|
| BirdDog (REST + VISCA) | 52381 | BirdDog cameras. Presets use port 8080. |
| VISCA over IP UDP | 52381 | Sony, BirdDog, Lumens, AVer, Panasonic and others |
| VISCA UDP without header | 1259 | PTZOptics and others |
| VISCA TCP | 5678 | PTZOptics and many OEM cameras |
| ONVIF | 80 | Minrray and many IP cameras. No focus control. |
| Hikvision (ISAPI) | 80 | Hikvision cameras. Not yet tested on a real camera. |
| vMix PTZ | – | Control through vMix, including virtual PTZ |

ONVIF and Hikvision need the camera's user and password (edit the camera). The password is stored encrypted. If a Hikvision camera rejects it, the program waits 10 minutes so that the camera does not lock the account.

**Standby (BirdDog):** the camera card shows whether the camera is on. The button matches: **Standby** while it is running, **Wake up** while it sleeps. Waking up takes up to a minute. If it says "no answer", you can still try **Wake up**; some cameras stay silent in standby.

**Control:** arrows, zoom, focus and speed; hold a button down. On a keyboard, the arrow keys and `+` / `-` work too.

**Presets:** a click moves to the preset. With **Save mode** on, a click stores the current position. If the presets are off by one, change **Preset 1 = VISCA 0**.

**Live preview:** a small live picture via NDI, RTSP, RTMP, HTTP or ONVIF, at most two at a time. It only runs while somebody is watching.

**Tally:** the camera lights red while it is live. This works with BirdDog X cameras (X1, X1 Ultra, MAX, X4 Ultra, X5 Ultra) and the P series. By default, Program and Mix 2 count as live, on an ATEM M/E 1. Cameras without tally are skipped.

#### Microphones

When adding one, choose the type or search the network. **Test all** shows whether every microphone answers.

| Microphone | What you have to do first |
|---|---|
| **Sennheiser TCC2** | Nothing. Port 45 must be reachable. |
| **Sennheiser TCC M** | In Sennheiser Control Cockpit, switch on **Third party access**, set a password and enter it on this page. Not yet tested on a real device. |
| **Shure MXA920 / 925 / 901** | Press **Switch talker position on** once. Port 2202 must be reachable. |

- **Blink** shows which microphone on the ceiling is meant (not on the TCC M).
- If a microphone is muted, the camera stays where it is. On the TCC2 and TCC M this also applies while the far end talks or somebody speaks in one of the microphone's exclusion zones.
- **Shure Optimize Tracking** (firmware 6.9 or newer): choose the reporter microphone and switch it on, then measure all zones again. The group itself is set up in Shure Designer.

##### Several sources in one room

Ceiling microphones, Dante and ATEM each have a switch and can be used together. The card **Tracking sources** sets the order: the topmost source where somebody is speaking decides the picture. The **handover time** (3 s) keeps the picture from jumping during short pauses.

#### Dante

Shows the level of every channel live and can move cameras accordingly.

1. Choose the **device** and press **Start**. You can use the Dante Virtual Soundcard (DVS), a Dante interface or an **AES67** stream straight from the network. AES67 needs no DVS, but it must be switched on in the sending Dante device.
2. Route the channels to this PC in **Dante Controller**.
3. Under **Dante tracking**, give each channel a camera and preset, enable it and save. Then (re)start the room.

- The channel that is talking is green. What counts is the loudest one above **Silence below**, with some **lead** and **hold time**. Each channel can have its own threshold.
- **vMix and tracker on the same PC:** set the DVS to **WDM** and choose "DVS Receive · all channels". An ASIO device always belongs to one program only.
- On Windows you can also meter playback devices, for example "DVS Transmit · all channels".

#### Triangulation

*BETA.* Uses several ordinary microphones (for example Rode NT5) to estimate in which zone somebody is speaking and moves to a preset. What counts most is which microphone hears the start of each syllable loudest.

1. Choose the **setup**: **A · 4 corners** (one microphone in each corner) or **B · Distributed** (left, back, right).
2. On the audio interface, switch on +48 V, set all channels to the same gain and switch off automatic level control.
3. Give each microphone a device and channel. Position, rotation and field size should be roughly right.
4. Run **Calibrate**. With different interfaces it is mandatory.
5. Click zones into the grid, assign camera and preset, plus a **wide shot** for unclear cases.
6. Try it with **Measure only**, then start it. **Start with the room** ties it to the room.

**Then follow the person** (switch at each zone, off by default): after moving to the preset, [Auto Tracking](#auto-tracking) looks for the person closest to the middle of the picture and follows them.

- Save the preset so that the zone is in the middle and a whole person fits in the picture. The camera needs a picture (NDI or stream).
- While the camera follows someone, it only changes zone after somebody has clearly spoken in another zone for 3 seconds (adjustable). If the sound is unclear, it stays with the person.
- If the person is gone for a while, the camera returns to the preset of the zone.
- Wrong person? Click the right one in the picture on the Auto Tracking page. The hand sign "off" applies until the camera is sent to a zone again.
- Limits, speed and excluded areas come from the Auto Tracking page. In test mode the camera follows nobody.

Other settings:

- **Threshold:** higher = calmer but more wide shots; lower = a zone more often, but also the wrong one more often.
- **Prefer the walking person:** seated people only get the picture once the walking person has been silent for a while. Taught seats make this more precise.
- **Simulation:** up to eight imaginary people, to try things out without microphones. The cameras stay put.
- The yellow dot is only an estimate. The cameras follow the zone. Reverb and loudspeakers make the result less precise.

#### Auto Tracking

*BETA.* The camera follows one or two people by itself. The program detects them in the camera picture, entirely on this PC. It needs a picture of the camera (NDI or stream) and working camera control.

> **Computer:** Auto Tracking needs at least 6 processor cores (guideline), because the PC searches the picture for people all the time.

1. Choose the camera and press **Detect only**. Frames appear around the people; the camera does not move yet.
2. If the detection is right, press **Start**.
3. To follow a certain person, click them in the picture. Click again to let go.

| Setting | What it is for |
|---|---|
| **Follow whom?** | One or two people. With two, the camera zooms so that both fit. |
| **Always take those in front** | Switches to the person who is clearly further in front. On by default. |
| **Minimum size** | Anyone smaller in the picture is not chosen, for example the audience far back. Off by default. |
| **Shot size** | Full body, half body or close. Default: leave the zoom alone. |
| **Rest zone** and **speed** | Larger rest zone and lower speed = calmer picture. |
| **When nobody is left** | Stay, home position or a preset. |
| **Limits** | How far the camera may pan, tilt and zoom in at most. Not available via vMix PTZ. |
| **Excluded areas** | Areas in the picture where nobody is chosen, for example the audience. |
| **Hand signs** | Right hand above the head = off, left hand = on again. |
| **Pictures per second** | Fewer = less load on the PC. Lower it if vMix on the same PC stutters. |

- Manual control, presets, the room tracker, triangulation and the lighting desk always have priority. Auto Tracking then pauses briefly (8 s) and continues.
- If a followed person was gone, the program recognizes them by their clothes: anyone you clicked for up to 10 minutes, others for up to 20 seconds and only if **Always take those in front** is off. It uses no faces and saves nothing. With similar clothes it does not guess.
- If the picture fails, the camera stops.
- If the camera moves in the wrong direction, switch on **Reverse pan** or **Reverse tilt**.

Based on AVStream-Autotrack by Sergey Korneyev, person detection RTMO by OpenMMLab.

### Video mixers and lighting

#### vMix

vMix is optional. Without it only the cameras move.

1. Enter the **host / IP of the vMix PC** and press **Test connection**. The port is normally 8088.
2. Give each camera its vMix **input** and its **outputs**: `1` = Program, `2` to `16` = Mix. The tracker reads by itself which mixes exist.
3. Switch on **Control vMix** and save.

| Setting | Meaning |
|---|---|
| **Transition** | Cut, Fade and others, also Stinger 1 to 4 from vMix. |
| **Travel time** | How long the camera needs to reach its preset. The cut happens after that (default 2.5 s). |
| **Live protection** | If a camera is live and has to move, vMix shows another picture meanwhile. |
| **Fallback input** | The picture used by live protection, for example a wide shot. |
| **Main switch** | Switches vMix off for all rooms at once. |

The vMix password is stored encrypted and only works on this PC and for this Windows user.

#### PiP & Logo

*BETA.* Shows the camera small inside a presentation and displays a logo. Needs vMix.

**Setup (technicians only)**, three questions and one save:

1. **Where does your presentation run?** Choose the vMix input. Any input that shows your slides will do: PowerPoint, screen capture, NDI or capture card. **Keep the presentation live:** while this input is live, the tracker does not cut to a camera. The cameras still move to their presets, and the small picture still changes. This switches on together with question 2.
2. **Show the speaker small in the presentation?** Under **What should be shown?** choose **Automatic** (changes with the speaker), **Always** a vMix mix, or **Always** one particular camera. With a mix, the tracker switches the cameras on that mix and the small picture always shows its output. For this, the mix must be set as the output of the cameras on the vMix page. Below it, assign each camera its vMix input. This is the same assignment as on the vMix page. **Hide when the room is stopped** removes the small picture when the room is stopped by hand or by the schedule. After starting, a fixed camera returns at once, otherwise it returns with the next speaker.
3. **Show a logo?** There are two ways:
   - **Title with an image field:** the title is only the frame in vMix. You upload the logos on this page and change them with a click.
   - **Finished input** that already shows your logo: the tracker only switches it on and off.

Nothing is sent to vMix before that. Afterwards set position and size in the picture on the page and upload the logo (PNG or JPG, 5 MB at most, up to 20 per room). Operators may do this too. Switching to the presentation remains your job.

- **Small picture ON / OFF:** button on this page, on **Room live** and in the tablet view, for operators too. OFF stays off when the speaker changes; the cameras still move to their presets. ON shows the current speaker or the fixed camera at once. The next time the room is started, it is ON again, unless the chosen scene switches it off. **Scenes** can do this too (Zones page).
- **Other layers:** the picture on the page also shows the other layers of the presentation with name, size and position from vMix. This is a view only, change them in vMix. If several presentations are selected, the buttons above it switch the view.
- **Resolution:** the pixel values on the page always refer to 1920 × 1080. For other resolutions in vMix, for example 2560 × 1440 or 4K, the tracker converts them. If you change the resolution in vMix, it sends size and position again with the next camera change. Use **Send again** to do it at once.
- **Another presentation:** if you choose another input in the setup, the small picture takes over the size and position there.
- **Logo transition:** the logo appears and disappears with the transition set for the overlay channel in vMix. Choose the transition and its duration in vMix.
- **Green screen:** if the edge of the picture is green, the tracker makes the green transparent. Use the switch below the logo to turn this off or on. For a finished input, set the color key in vMix instead.
- **vMix on another PC:** the tracker does not transfer the picture, it only tells vMix the path. Share a folder and enter it under **Advanced** in both folder fields.

#### ATEM

1. Switch on **use ATEM**, enter the IP address or press **Search**, then save.
2. Give each camera its **ATEM input**. The tally needs it.

- **Live:** Program and Preview buttons, CUT, AUTO, levels of all inputs, start and stop the stream. There is no video picture because the ATEM does not send one over the network.
- **ATEM tracking:** each audio channel of the ATEM gets a camera with preset, an ATEM input for fixed cameras, or both. With both, the camera moves first and the ATEM switches 1.5 s later. Transition: AUTO or CUT.
- The **main switch** disconnects the ATEM for all rooms.
- Stream address and stream key are never shown or stored.

#### Art-Net

A lighting desk controls the tracker, which receives DMX via Art-Net (UDP port 6454).

1. Switch on **Receive Art-Net**.
2. **Search desks** and choose which ones the tracker listens to. Without a selection it listens to all.
3. Add a **+ Mapping**, press **Learn** and move the fader on the desk. The channel is filled in.
4. Choose the action: scene, trigger zone, camera preset, ATEM input to Program, start or stop room, or hold zone / test mode while the channel is on.

A channel counts as on from 55 % and as off below 45 %. If the desk fails, nothing changes. Everything applies at once.

### Access and remote control

#### Web interface

The same pages as in the program window, for PC, tablet and phone in the local network. On a phone, the menu is at the bottom; all other pages are under **More**.

**Switching it on:** page **Web & API** → **Switch web interface on** → set a technician PIN (4 to 12 digits) → save. Then open the address shown in the browser, for example `http://192.168.10.5:8099`. If Windows asks about the firewall, allow **private networks**.

| Role | May do |
|---|---|
| **Technician** | Everything except the admin area, which only exists in the program window. |
| **Operator** | View, switch scene, hold zone, use PiP and logo. No settings. |
| **Room operator** | One room only: view, start and stop, scene, hold zone, test mode, operate the ATEM. |

- Each role has a **QR code** and a direct link for signing in without a PIN. **Create new** makes the old one invalid.
- The room operator PIN applies per room: choose the room first, then set the PIN.
- Under **Network card** you can limit access to one network.

**Security:** access only from the local network. PINs are only stored as a hash. After 3 wrong PINs, sign-in is locked for 30 seconds. A sign-in is valid for 8 hours. The connection is not encrypted (HTTP), so use it only in a network you trust.

`DigihubTracker.exe --web` starts only the web interface, without a window.

#### Stream Deck, Companion, Q-SYS and Crestron

The page **Help** offers ready-made templates. Switch on **API control** on the page **Web & API** first.

- **Bitfocus Companion and Elgato Stream Deck:** choose room and device, download the file and import it. All buttons are ready, including address and key. So do not pass the file on.
- **Q-SYS:** ready-made Lua script for a Text Controller. You enter the API key in Q-SYS.
- **Crestron (beta):** ready-made SIMPL+ module to copy. Paste it in SIMPL Windows under **File → New → New SIMPL+ Module**, compile it, drag it into the program and enter the API key at `ApiKey`. Create the buttons in Crestron Construct and connect them to the signals of the module in SIMPL. Construct itself only designs the touch panel. Needs a 3-Series or 4-Series processor on the same network.

#### Remote MIDI

MIDI desks (for example Akai APC mini mk2) on computers in the rooms control the tracker over the network and show its state. The separate program **DigiHub Tracker Remote Midi Tool** (formerly DigiHub Pult) runs on the computer in the room. Each desk belongs to exactly one room and can only switch that one. You set what the buttons do in the tracker; changes reach the desk within 3 seconds and switch nothing in the room.

**Setting it up**

1. Switch on the module **Remote MIDI** in the admin area. It is always off at first, also after an update.
2. Switch on **API control** on the page **Web & API**.
3. Page **Remote MIDI** → **+ New desk** → choose name and room. The page always shows only the desks of the room selected at the top.
4. Enter IP, port and key in the tool on the computer in the room. The key is shown only once. For Linux and Raspberry Pi you can download the details as a file named after the desk, for example `raum201-regie-akai-rmidi-config.json`: `sudo sh install.sh raum201-regie-akai-rmidi-config.json`, then delete the file.

| Function | Effect and light |
|---|---|
| **Start** | Starts the room. Bright while it is running. |
| **Stop** | Stops the room. The button must be held for 1 second. |
| **Scene** | Switches the scene. Bright = selected. |
| **Hold zone** | Holds the zone. Blinking = held, bright = currently switched. |
| **Release** | Releases the held zone. |
| **vMix** | Triggers a function in the vMix of this room, see below. |
| **Small picture (PiP)** | Shows or hides the small picture, like the button in the tracker. Bright = on. Needs PiP set up for the room. |
| **Signal: fault** | Blinks (red) when a microphone, camera, vMix or another source fails, or when the room no longer starts by itself. |
| **Signal: warning** | Blinks (yellow) when a connection is slow, the microphone is muted or the held zone is not set up. |
| **Signal: room ends soon** | Blinks (blue) before the schedule switches the room off. 5 minutes by default, 1 to 60 per button. Only with an entry in the schedule or iCal. |

- The desk reports which device it is. The page then shows its look and remembers it. So far there is a view for the Akai APC mini mk2, other devices appear as a plain grid with the buttons they really have.
- **Live values** show each press and each fader movement on the page, with the MIDI values.
- **Faders** can set volumes in vMix: click a fader and choose **Master**, **Bus A** to **G** or a single input under **Set level for**. **At most** limits the volume. No fader is assigned at first, and the starter layout leaves them as they are.
- To avoid jumps in volume, a fader only takes over once it has reached the volume in vMix. The page shows whether it is waiting. This needs a desk program in the room that supports faders.
- **Learn:** click **Learn** and press a button or move a fader on the desk. The page selects it and you choose its function. While learning, the desk switches nothing in the room. Learning ends with **Stop learning**, when you leave the page, or after 1 minute without a press.
- **vMix buttons:** choose what vMix should do: send an input to program or preview, cut, fade, fade to black, overlays 1 to 4, mute an input, the master or bus A to G, recording, stream, playback or a script. **Custom function** takes any other function name from the vMix shortcut list, with input and value if needed.
  - The button is bright while the function is on. With cut, fade, scripts and custom functions it cannot show that. It is dark when vMix does not answer or the input is missing.
  - Recording and stream must be held for 1 second.
  - vMix must be set up for the room (page **vMix**). While tracking is running, it may switch the picture again at the next speaker.
- **Move:** click **Move** above the desk and drag a button or fader to its new place, or click it and then the new place. If the place is taken, both swap. It takes effect after saving.
- **Edge buttons:** on the Akai APC mini mk2, the 8 buttons on the right (green) and the 8 at the bottom (red) can be assigned too. Their colour is fixed, and they are dark until their function is active.
- **Protecting the LEDs:** when nobody presses anything and nothing changes in the room, the lights become dim after 5 minutes and go off after 60 minutes. Both times can be set per desk, also to **never**. Fault, warning and room ends soon keep blinking. When the lights are off, the first press only wakes the desk and switches nothing.
- Live values, Learn, edge buttons and dimming need version 1.5.0 or newer of the tool in the room.
- Colours can be chosen per button. Signal buttons are dark otherwise, and pressing them does nothing.
- If the **whole grid blinks red**, the desk has no connection to the tracker. After 5 minutes only one button keeps blinking. If it blinks **purple**, the key is wrong or the desk is blocked.
- If a scene or zone no longer exists, the button stays dark and the page shows a note.
- **Block** and **New key** work at once. Restoring a backup does not unblock blocked or deleted desks.
- Only technicians see the page. The connection is not encrypted (HTTP), so use it only in a network you trust.

#### API control

Any button that can call a web address can control a room (GET or POST), for example a Shelly.

**Switching it on:** page **Web & API** → **Switch API control on**. This creates a key; click it to show it. **Create new key** makes all old addresses invalid. If you want, the API gets its own port and its own network card.

```
http://<PC>:<port>/remote/<room>/<command>?key=<key>
```

The key can also be sent as header `X-API-Key`. Ready-made addresses are on the page **Room live** (card **API commands**) and, without the key, in the file `api_steuerung.txt` in the data folder.

| Command | Effect |
|---|---|
| `start` / `stop` / `toggle` | Start, stop or toggle the room. |
| `status` | State as JSON (running, zone, scene, test mode, rest position, number of warnings). With `&format=text` only `running` / `stopped`. |
| `scene/<name or id>` | Switch the scene. `scene` without a name lists all scenes and the current one. |
| `hold/<zone>` | Hold a zone, optional `&minutes=15` (1–1440). |
| `release` | Release a held zone. |
| `test/on`, `test/off`, `test/toggle` | Test mode, optional `&minutes=` (1–480). |

- `scene`, `hold`, `release` and `test` also work while the room is stopped and then apply from the next start.
- A second `start`, `stop` or `toggle` within 1.5 s is ignored.
- Every command is written to `events.log`, the key never is.

| Code | Meaning | Typical cause | What to do |
|---|---|---|---|
| `200` | OK | Command carried out (or status returned). | – |
| `400` | Invalid request | Zone does not exist (`hold/9`) or is not a number (`hold/abc`); invalid minutes (`minutes=abc`, 0, negative, too large); unknown test action (`test/vielleicht`). | Check the zone number, the minutes (test 1–480, hold 1–1440) and the spelling of the command. |
| `403` | Key wrong | Key missing, mistyped, or replaced with **New key**. | Copy the current key from **Web & API** (click the blurred key to show it). |
| `404` | Not found | Unknown room or unknown scene. | Check the spelling of the room and scene names; `scene` without a name lists all scenes. |
| `429` | Locked | 5 wrong keys in a row: the API is locked for 60 seconds. | Wait 60 s, then send the correct key. |

### System

#### Network scan

Searches the network and recognises Sennheiser and Shure microphones, BirdDog cameras, vMix and ATEM. Choose a network card or enter a network (for example `192.168.10.0/24`, at most 1024 addresses) and start.

#### Backup

- **Create backup** packs all rooms, measurements and settings into a ZIP file, without logs.
- **Restore** replaces all rooms and settings. The current state is backed up automatically first.
- Passwords and the API key only work on the PC where they were saved. Enter them again on another PC.

#### Updates

The program looks for a new version at every start and then every 24 hours. If there is one, the **Update** button turns green. **Install** downloads it, checks the checksum and starts the setup. Rooms and window then continue by themselves, and the program shows once what is new.

#### Log and debug

The page **Log** shows the log files live, with a filter.

| File | Content |
|---|---|
| `tracker.log`, `run.log` | The running room: zone changes, presets, switching, errors |
| `ui.log` | What was done in the program for this room |
| `events.log` | Important actions of all rooms: sign-ins, changes, API, schedule |
| `app.log` | Program in general |
| `camera.log`, `vmix.log`, `atem.log`, `dante.log`, `artnet.log`, `triang.log`, `autotrack.log` | One area each, for troubleshooting |

Switch **debug** on at the top: off → `-v` (every reading and command) → `-vv` (raw data too). The device pages then show a **Diagnostics** card with response times, **Measure now** and **Check route**. The program never changes network routes itself. Debug stays on until the program is closed.

#### Admin area

Only in the program window or the terminal, protected by the system PIN. After 3 wrong PINs, entry is locked for 30 seconds.

**Modules:** switch off whole parts you do not need: vMix, PiP & Logo, ATEM, Dante, Triangulation, Auto Tracking, Art-Net, Schedule and Remote MIDI. A module that is off disappears from the menu and does not run; its name, fields and hints also disappear from all other pages. Only the help, the changelog, these switches and the content of the logs still mention it; its settings are kept. This works at once. PiP & Logo needs vMix. After a new installation, PiP & Logo, ATEM, Dante and Triangulation are off; switch them on here when you need them. An update changes nothing. Remote MIDI is always off until you switch it on here, because it opens an access point on the network. The same switches are in `modules.json` in the data folder.

**Maintenance** (program window only, at the bottom of the page) shows how much storage the data folder uses, split into rooms and settings, logs, backups and window cache. Below are three buttons:

- **Restart** closes the program and starts it again. Running rooms stop briefly and start again afterwards.
- **Delete logs** empties all log files. Running rooms keep running; only their `run.log` is kept until they are stopped.
- **Delete all data** resets the program: rooms, measurements, schedules, settings, PINs, QR codes, API key and statistics. A backup is made first (`Automatisch_vor_Loeschen_…`); you can restore it under **Backup**. Backups and logs are kept. Before you do this, close other tracker processes on the PC, for example the one started with Windows.

**Expert settings** apply to all rooms. Wrong values can make tracking unusable.

| Setting | Default | Range |
|---|---|---|
| Measuring time per point (s) | 8 | 1–60 |
| Readings per second while measuring | 4 | 1–20 |
| Smallest zone radius (°) | 8 | 1–90 |
| Largest zone radius (°) | 45 | 1–180 |
| Zone radius without neighbour (°) | 20 | between smallest and largest |
| Zone tolerance (× radius) | 1.25 | 1–2. Larger = no gaps between zones, 1 = strict. |
| Zone hysteresis (°) | 3 | 0–20. Larger = calmer at zone borders. |
| Microphone polling interval (s) | 0.25 | 0.05–5 |
| Same zone this often in a row → switch | 3 | 1–50 |
| Lock time after a switch (s) | 5 | 0–600 |
| Watchdog: restarts in 10 min before giving up | 5 | 0–20 (0 = off) |

Rooms with their own values in `room.json` take precedence.

**Files:** calibration and logs can be stored elsewhere, for example in `D:\Logs\DigiHub\{room}\tracker.log`. Placeholders are `{data}` (data folder), `{room}` (room name) and `{room_dir}` (room folder). Running rooms use new paths only after a restart.

### Reference

#### How tracking works

1. The tracker asks all microphones 4 times per second where somebody is speaking.
2. The nearest zone wins. At zone borders the current zone stays until another one is clearly closer.
3. If the same zone is detected 3 times in a row, it switches.
4. The cameras move to their presets. If one of them is live, vMix shows another picture meanwhile (live protection).
5. After the travel time, the picture is cut to the new camera.
6. It then waits at least 5 seconds (lock time) before switching again. Only a zone with a higher priority may do so earlier.

Hold zone, fixed zone and pause always come first. A running room picks up changed settings after about 2 seconds.

#### Command line

All options work with `DigihubTracker.exe` and with `python digihub_tracker.py`.

| Option | Description |
|---|---|
| *(none)* | Open the program window (terminal if no window is possible) |
| `--window` / `--tui` | Force the program window / the terminal UI |
| `--room <name>` | Open this room directly |
| `--room <name> --run` | Run one room without a user interface |
| `--autostart` | Start all ready rooms with autostart |
| `--autostart --watch` | The same, and restart crashed rooms |
| `--boot` | What **Start with Windows** runs |
| `--web` | Start only the web interface |
| `--web-port <port>` | With `--web`: a different port for this call |
| `--list` | Status of all rooms |
| `--ndi-scan` | Search for NDI sources |
| `--autotrack-test` | Check whether person detection works |
| `--test-crypto` | Check whether password encryption works |
| `--check-update` / `--update` | Look for updates / install the update |
| `--data-dir <folder>` | Different data folder for this call |
| `-v` / `-vv` | More detail in console and log |
| `--version` / `-h` | Version / help |

#### Terminal UI

For PCs without a window or for working in the console: `--tui` or Start menu → **Terminal UI**. It can create, measure and operate rooms. Set up triangulation, Auto Tracking, PiP & Logo, Art-Net and the schedule in the window or browser.

In the **rooms overview**: `Enter` open, `s` start, `x` stop, `a` autostart, `o` logs, `d` delete, `q` quit.

In a **room**:

| Key | Action | Key | Action |
|---|---|---|---|
| `r` | Back to the rooms | `t` | Tracker monitor |
| `z` | Zones | `s` | Network scan |
| `c` | Cameras and microphones | `l` | Live view |
| `m` | vMix | `o` | Logs |
| `k` | Calibrate | `v` | Switch debug |
| `p` | Start / stop | `e` | Admin |
| `j` | PTZ control | `b` | Backup |
| `x` | Scenes, hold, test mode, tally | `h` | Help |
| `g` | Language | `q` | Quit |

#### Files and folders

All data is in the **data folder**, separate from the program:

| System | Default |
|---|---|
| Windows | `%LOCALAPPDATA%\DigiHub Tracker` |
| macOS | `~/Library/Application Support/DigiHub Tracker` |
| Linux | `~/.local/share/DigiHub Tracker` |

Up to version 1.63.8 the folder was called `TCCBirdDogTrack`. The tracker renames it once at the first start; nothing is lost. If an old tracker is still running, it does so at the next start. After that, versions before 1.63.9 no longer find the data.

To change it: terminal UI → Options → **Config folder**, stop all rooms first.

```
settings.json, admin.json     Language, expert settings
modules.json                  Modules on/off
webremote.json                Web interface and API (PINs only as hash, key encrypted)
api_steuerung.txt             All API addresses, without the key
vmix_global.json              vMix main switch
atem_global.json              ATEM main switch
artnet.json                   Art-Net
pulte.json                    Remote MIDI
schedule.json                 Schedule: entries and days off
schedule_state.json           Schedule: what has already been done
schedule_ical.json            iCal link (encrypted) and the texts of the rooms
schedule_ical_cache.json      Last loaded calendar entries
clock.json                    Time server and the last checked time
update.json                   Update source (optional), also a second server
logs/                         Log files, one subfolder per room
backups/                      Backups
rooms/<room>/
  room.json                   Devices and settings of the room
  zones.json, calib.json      Zones and measurements
  plan.json, plan_image.*     Floor plan
  stats/                      Statistics, one file per day
rooms_geloescht/              Deleted rooms
```

#### Settings in room.json

Almost everything can be set in the program. These keys are for fine-tuning in `rooms/<room>/room.json`.

| Key | Default | Description |
|---|---|---|
| `tcc2_hosts` | – | TCC2 microphones: `{"name": "IP"}` |
| `cameras` | – | Cameras: `{"name": "IP"}` |
| `camera_ndi` | – | NDI name for each camera, used to refresh the IP |
| `camera_ptz` | BirdDog | PTZ settings for each camera (see below) |
| `autostart` | `true` | Start the room automatically |
| `manual_stop` | `false` | Set automatically when the room is stopped by hand |
| `poll_interval` | admin | Seconds between two TCC2 queries (overrides the admin value) |
| `stable_polls` | admin | How many times in a row the same zone must be detected (overrides the admin value) |
| `cooldown_sec` | admin | Lock time after a switch (overrides the admin value; set by the vMix screen) |
| `calib_seconds` | admin | Measuring time per point (overrides the admin value) |
| `birddog_api` | `"rest"` | `"rest"` = BirdDog REST API (port 8080), `"legacy"` = older GET call |
| `tcc2_protocol` | `"ssc"` | `"ssc"` = Sennheiser Sound Control (port 45). `"http"` reads `tcc2_url` instead (only for special setups). |
| `tcc2_port` | `45` | SSC port of the TCC2 |
| `tcc2_timeout` | `2.0` | Timeout of a TCC2 query in s |
| `tcc2_elevation` | `"auto"` | `"auto"` (from the calibration), `"down0"` (0° = straight below the mic), `"down90"` (90° = straight below). Set on the web Zones page. |
| `subnet` | auto | Subnet for the TCC2 and vMix search, for example `"192.168.10.0/24"` |
| `ndi.scan_seconds` | `5.0` | Length of the NDI scan |
| `ndi.extra_ips` | `""` | Extra IPs for NDI discovery in other subnets, comma-separated |
| `ndi.groups` | `""` | NDI groups (empty = default "public") |
| `ndi.lib_path` | `""` | Fixed path to the NDI library |
| `ndi.use_sdk` | `true` | Use the NDI runtime for the search |
| `ndi.use_mdns` | `true` | Use mDNS when the NDI runtime is not available |
| `ndi.camera_patterns` | `["birddog"]` | Name parts that mark an NDI source as a BirdDog camera |

**vmix**

| Key | Default | Description |
|---|---|---|
| `host`, `port` | `""`, `8088` | vMix address |
| `user`, `password_enc` | – | Login. Set the password in the UI only (it is stored encrypted). |
| `enabled` | `true` | Switch vMix on zone change |
| `transition` | `"Cut"` | Transition (see vMix switching) |
| `duration` | `500` | Transition duration in ms |
| `live_protect` | `true` | Live protection |
| `fallback_input` | `""` | Fallback input during live protection |
| `default_travel` | `2.5` | Travel time in s if none is set for the camera |
| `cameras` | – | `{"cam": {"input": "2", "mixes": [1, 3], "travel": 2.5}}`. `mixes`: 1 = Program, 2–16 = Mix 2–16 |

**camera_ptz** (for each camera)

| Key | Description |
|---|---|
| `protocol` | `"birddog"`, `"visca_udp"`, `"visca_raw_udp"`, `"visca_tcp"`, `"onvif"`, `"hikvision"` or `"vmix"` |
| `port` | VISCA port (default depends on the protocol) |
| `address` | VISCA address 1–7 |
| `preset_offset` | `1` = preset 1 is VISCA 00 |
| `input` | vMix PTZ: vMix input of the camera |
| `virtual_inputs` | vMix PTZ: virtual inputs for preset 1, 2, … |

Example:

```json
{
  "room": "Seminar1",
  "tcc2_hosts": { "tcc2_1": "192.168.10.51" },
  "cameras": { "cam_vorne": "192.168.10.61", "cam_hinten": "192.168.10.62" },
  "camera_ndi": { "cam_vorne": "BIRDDOG-P200 (CAM)" },
  "camera_ptz": { "cam_hinten": { "protocol": "visca_tcp", "port": 5678, "address": 1 } },
  "autostart": true,
  "stable_polls": 4,
  "cooldown_sec": 8.0,
  "vmix": {
    "host": "192.168.10.20", "port": 8088, "enabled": true,
    "transition": "Fade", "duration": 500, "live_protect": true,
    "cameras": {
      "cam_vorne":  { "input": "2", "mixes": [1] },
      "cam_hinten": { "input": "3", "mixes": [1, 3], "travel": 3.0 }
    }
  },
  "ndi": { "extra_ips": "192.168.20.61" }
}
```

The environment variable `NDI_LIB_PATH` can also point to the NDI library.

#### Troubleshooting

| Problem | Solution |
|---|---|
| **Room does not start** | The room card says what is missing. Does another running room use the same camera? Otherwise look at **Log** → `run.log`. |
| **Camera does not move** | Page **Cameras** → **Test connection**. Are IP, port and connection type right? Is VISCA over IP on in the camera? |
| **Room runs but nothing switches** | Is the scene on pause? Is a zone held or test mode on? Look at the bar at the top. |
| **Presets are off by one** | Change **Preset 1 = VISCA 0** for the camera. |
| **NDI search finds nothing** | Is the NDI 6 Runtime installed? Is the camera in the same network? Otherwise add its IP in the NDI search. |
| **Microphone sends no data** | Page **Microphones** → **Test all**. TCC2 needs port 45, TCC M port 443, Shure port 2202. |
| **Shure: no direction** | Press **Switch talker position on**. |
| **Wrong zone** | Measure the zone again and stand still. Are two zones too close together? |
| **Zone jumps right below the microphone** | Choose a layout with a center (5 or 7 zones) and check the TCC2 elevation. |
| **Switches too nervously or too slowly** | Change lock time and stable polls on the page **Zones**. |
| **vMix does not switch** | Is the main switch on? Is **Control vMix** on? Does the camera have an input and an output? |
| **vMix cuts too early** | Increase the camera's **travel time**. |
| **Viewers see cameras moving** | Switch on **live protection** and choose a fallback input. |
| **ATEM does not connect** | Is the main switch on? Is the IP right? With debug on, use **Check route**. |
| **Dante device is missing** | Is the DVS started? Switch off the filter **Dante only** to see all devices. |
| **Auto Tracking follows the wrong person** | Click the right person, draw an excluded area or raise the minimum size. |
| **Auto Tracking is jerky** | Lower the speed, enlarge the rest zone. |
| **Schedule does not start** | Is it paused, or is it a day off? Was the PC on and the program open? Is there a warning about the PC clock? The entry shows the reason. |
| **iCal finds no entry** | Is the text really in the entry? Does it have a time? Press **Load now**. Some calendars pass changes on late. |
| **Browser does not open the page** | Is the web interface on? Same network? Program allowed in the firewall? Port already in use? |
| **API: 403** | The key is wrong or has been renewed. |
| **Password cannot be read** | The data comes from another PC. Enter the password again. |
| **None of this helps** | Set debug to `-vv`, repeat the problem and look at the log. |

---

<a id="deutsch"></a>

## Deutsch

DigiHub Tracker verbindet Mikrofone mit Kameras und Bildmischern: Spricht jemand, fährt die passende Kamera auf ihr Preset, und auf Wunsch schaltet vMix oder ein ATEM auf sie um.

Dieses Handbuch folgt dem Menü im Programm. Für den Anfang reichen die ersten drei Kapitel. Im Programm selbst erklärt ein Klick auf das **?** neben einer Einstellung, was sie macht.

### Inhalt

- **[Erste Schritte](#erste-schritte)**: [Voraussetzungen](#voraussetzungen) · [Installieren](#installieren) · [Den ersten Raum einrichten](#den-ersten-raum-einrichten) · [Fenster, Hintergrund und Autostart](#fenster-hintergrund-und-autostart)
- **[Täglicher Betrieb](#täglicher-betrieb)**: [Übersicht](#übersicht) · [Raum live](#raum-live) · [Zeitplan](#zeitplan) · [Statistik](#statistik)
- **[Raum einrichten](#raum-einrichten)**: [Zonen](#zonen) · [Kameras](#kameras) · [Mikrofone](#mikrofone) · [Dante](#dante-1) · [Triangulation](#triangulation-1) · [Auto Tracking](#auto-tracking-1)
- **[Bildmischer und Technik](#bildmischer-und-technik)**: [vMix](#vmix-1) · [PiP & Logo](#pip--logo-1) · [ATEM](#atem-1) · [Art-Net](#art-net-1)
- **[Zugriff und Fernsteuerung](#zugriff-und-fernsteuerung)**: [Weboberfläche](#weboberfläche) · [Stream Deck, Companion, Q-SYS und Crestron](#stream-deck-companion-q-sys-und-crestron) · [Remote MIDI](#remote-midi-1) · [API-Steuerung](#api-steuerung)
- **[System](#system-1)**: [Netzwerk-Scan](#netzwerk-scan) · [Sicherung](#sicherung) · [Updates](#updates-1) · [Protokoll und Debug](#protokoll-und-debug) · [Admin-Bereich](#admin-bereich)
- **[Nachschlagen](#nachschlagen)**: [So funktioniert das Tracking](#so-funktioniert-das-tracking) · [Kommandozeile](#kommandozeile) · [Terminal-Oberfläche](#terminal-oberfläche) · [Dateien und Ordner](#dateien-und-ordner) · [Einstellungen in room.json](#einstellungen-in-roomjson) · [Fehlerbehebung](#fehlerbehebung)

### Erste Schritte

#### Voraussetzungen

- **PC:** Windows 10 oder 11 (64-Bit), empfohlen. Linux und macOS gehen auch. Mit [Auto Tracking](#auto-tracking-1) braucht der Rechner mindestens 6 Prozessorkerne (Richtwert).
- **Netzwerk:** Der PC muss Mikrofone, Kameras und Mischer erreichen. Liegt ein Gerät in einem anderen Netz, hilft **Route prüfen** (siehe [Protokoll und Debug](#protokoll-und-debug)).
- **Mikrofone**, eine oder mehrere Arten: Sennheiser TCC2 oder TCC M, Shure MXA920 / MXA925 / MXA901, Dante, der Ton eines ATEM oder normale Mikrofone (Triangulation).
- **Kameras:** BirdDog, VISCA over IP, ONVIF, Hikvision oder vMix PTZ. Bei VISCA-Kameras muss **VISCA over IP** in der Kamera eingeschaltet sein.
- **vMix** (freiwillig): Der **Web Controller** muss an sein (Standard-Port 8088). vMix PTZ braucht die Edition 4K oder Pro.
- **ATEM** (freiwillig): im selben Netz erreichbar. USB ist nicht nötig.

#### Installieren

**Windows:** `DigihubTracker_Setup_<version>.exe` mit Administratorrechten ausführen. Das Setup

- installiert nach `C:\Program Files\DigihubTracker`,
- fragt, ob das **Remote Midi Tool** dazu soll (optional, Download von GitHub; ist es schon da, fragt es nicht),
- lädt die **NDI 6 Runtime** und installiert sie, falls sie fehlt (abwählbar),
- legt Startmenü-Einträge an: **DigihubTracker**, **Status aller Räume**, **Terminal-Oberfläche**, **Nach Updates suchen**, **Anleitung** und **DigihubTracker entfernen**,
- kann auf Wunsch eine Desktop-Verknüpfung anlegen und Räume beim Windows-Start starten.

Ist das Programm schon da, fragt das Setup: **Reparieren / Aktualisieren** (Standard) oder **Neu installieren** (löscht vorher den Programmordner). Räume, Kalibrierung und Einstellungen bleiben in beiden Fällen erhalten.

**Linux:** `DigihubTracker_<version>_linux.tar.gz` entpacken und `./install.sh` ausführen. Das Programm kommt nach `~/.local/bin` und ins Anwendungsmenü. Es braucht:

```bash
sudo apt install gir1.2-gtk-3.0 gir1.2-webkit2-4.1 libportaudio2
```

`./install.sh --remove` entfernt es wieder, die Daten bleiben. Ohne Desktop oder ohne GTK startet die Terminal-Oberfläche.

**macOS:** Das Paket `DigihubTracker_<version>_mac_<arch>.tar.gz` entpacken (`arm64` für Apple Silicon, `x86_64` für Intel). Beim ersten Start mit Rechtsklick → **Öffnen** freigeben. Auto Tracking gibt es auf Intel-Macs nicht.

**Deinstallieren (Windows):** über Einstellungen → Apps oder das Startmenü. Räume und Einstellungen bleiben, außer du hakst **Auch Räume, Kalibrierung und Einstellungen löschen** an.

#### Den ersten Raum einrichten

1. **DigihubTracker** starten. Fragt das Programm beim ersten Start nach dem Datenordner, passt der Standard.
2. **+ Raum erstellen** klicken und einen Namen vergeben (Buchstaben, Ziffern, `_` und `-`).
3. Das Programm führt dich durch die Schritte, mit **Weiter** in der Hinweisleiste:
   1. **Zonen-Aufteilung:** Wie viele Stellen soll es geben, an denen jemand spricht?
   2. **Mikrofone** hinzufügen, am einfachsten über die Netzwerksuche.
   3. **Kameras** hinzufügen und die Presets speichern.
   4. **Zonen messen:** an jede Stelle stellen, sprechen, Kamera und Preset auswählen.
4. Den Raum mit **Start** starten. Sprich an verschiedenen Stellen und schau auf der Seite **Raum live** zu.
5. Klappt alles, kannst du [vMix](#vmix-1) oder den [ATEM](#atem-1) dazunehmen.

Ein Raum mit Deckenmikrofonen ist **bereit**, wenn Zonen, Kameras, Mikrofone, alle Messungen und alle Presets da sind. Fehlt etwas, steht es auf der Raumkarte. Mit [Dante](#dante-1) oder [ATEM](#atem-1) als Quelle reichen Kameras und zugeordnete Kanäle.

> **Tipp:** Zum Messen die Weboberfläche auf dem Handy öffnen. Dann kannst du an der Stelle stehen bleiben und dort auf **Messen** tippen.

#### Fenster, Hintergrund und Autostart

**Anzeigegröße:** Der Knopf „Aa“ oben neben DE/EN öffnet einen Schieber von 80 bis 150 %. Es gibt ihn nur im Programmfenster, die Einstellung wird gemerkt. Im Webbrowser nimmst du dessen eigenen Zoom.

- **Speichern:** Auf jeder Seite gleich. Sobald du etwas änderst, erscheint ganz unten eine Leiste mit **Verwerfen** und **Speichern**. Sie sagt, was noch offen ist, und speichert alles auf einmal. Manche Schalter wirken sofort, dann kommt keine Leiste.
- **Nicht gespeichert:** Wechselst du die Seite oder den Raum, ohne zu speichern, fragt das Programm: hier bleiben, verwerfen oder speichern und weiter. Beim Schließen des Programmfensters fragt es nicht, also vorher speichern.
- **Fenster schließen**, während Räume laufen: Das Programm fragt, ob die Räume beendet werden oder im Hintergrund weiterlaufen sollen.
- **Minimieren** geht in die Taskleiste. Wer den Infobereich neben der Uhr lieber mag, schaltet das dort im Rechtsklick-Menü des Symbols ein.
- **Mit Windows starten:** Einschalten in der [Terminal-Oberfläche](#terminal-oberfläche) unter Optionen → **Mit Windows starten**. Nach dem Anmelden starten dann die Räume mit Autostart und die Weboberfläche von selbst. Das Setup bietet beim Installieren einen Autostart nur für die Räume an.
- **Watchdog:** Stürzt ein laufender Raum ab, startet ihn das Programm neu. Nach zu vielen Abstürzen in 10 Minuten (Standard 5) gibt es auf und meldet es.
- Eine Kamera darf in mehreren Räumen stehen. Ein Raum startet aber nicht, solange ein anderer laufender Raum dieselbe Kamera benutzt.
- **Sprache:** Deutsch oder Englisch, oben umschaltbar.

### Täglicher Betrieb

#### Übersicht

Alle Räume als Kacheln: läuft oder gestoppt, wer gerade spricht, Zustand der Geräte, Warnungen und der nächste Termin. **Start** und **Stopp** sind direkt auf der Kachel, ein Klick auf die Kachel öffnet **Raum live**.

- **Raum nicht fertig:** Auf der Kachel steht, was zum Starten noch fehlt. Ein Klick darauf öffnet die passende Seite.
- **Raum löschen:** 🗑 auf der Kachel, dann den Raumnamen eintippen. Der Raum landet im Ordner `rooms_geloescht` und lässt sich von dort zurückholen.
- **Tablet-Ansicht:** große Knöpfe ohne Menü. Auch direkt über die Adresse mit `#tablet` am Ende.
  - **Ein Raum:** Live-Bild, Zonen, **Automatik**, Szenen, Start/Stopp. Ein Raum-Bediener landet direkt hier. Bei mehreren Räumen auf der Kachel **Bild und Zonen** drücken, **Alle Räume** führt zurück.
  - **Zone festhalten:** Zone antippen. Sie bleibt gehalten, bis du **Automatik** drückst.
  - **Bild:** Bei **Bild folgt** zeigt es die Kamera, die in vMix live ist, sonst die Kamera der gehaltenen oder erkannten Zone. Ein Kamera-Knopf ändert nur das Bild auf dem Tablet, es geht nichts live. Die Kamera braucht dafür eine Vorschau (NDI, Stream, ONVIF oder Hikvision).
  - **Start/Stopp:** für Techniker und Raum-Bediener, nicht für den allgemeinen Bediener.
- **Leiste oben:** zeigt, was für den gewählten Raum wichtig ist. Grün heißt in Ordnung, rot heißt Problem. Ein Klick zeigt jede Warnung mit einem Hinweis, was zu prüfen ist.

#### Raum live

Der Grundriss zeigt Zonen, Kameras und Mikrofone. Ein leuchtender Punkt zeigt, wo ungefähr gesprochen wird. Kameras im Programm sind rot, in der Vorschau grün.

| Bedienung | Wirkung |
|---|---|
| **Szene** | Fertige Betriebsart wählen, zum Beispiel „Vortrag“ oder „Pause“. |
| **Zone halten** | Schaltet sofort auf die Zone und bleibt dort, bis **Freigeben** oder bis die Zeit um ist. |
| **Testmodus** | Der Tracker erkennt alles, schaltet aber nichts live, nur in die vMix-Vorschau. Endet nach 60 Minuten von selbst, **+30 min** verlängert. |

**Grundriss bearbeiten:** Zonen, Kameras und Mikrofone lassen sich verschieben, Mikrofone auch drehen. Ein eigenes Bild als Hintergrund geht ebenfalls (PNG, JPG, WebP). Das Drehen ändert nur die Anzeige. Der blaue Punkt am gestrichelten Kreis ändert den Radius einer Zone.

> Wird ein Deckenmikrofon nach dem Messen wirklich gedreht oder umgehängt, müssen alle Zonen neu gemessen werden.

#### Zeitplan

Der Zeitplan startet und stoppt Räume nach Uhrzeit, für alle Räume auf einer Seite. Es gibt Monats-, Wochen- und Tagesansicht.

**Termin anlegen:** **+ Termin** oder einen Tag anklicken. Dann Räume, Wochentage oder ein Datum und die Uhrzeit eintragen.

- **Kameras vorher aufwecken:** 3 Minuten vorher werden Kameras aus dem Standby geholt. Das geht mit BirdDog- und anderen VISCA-Kameras, solange sie Strom haben.
- **Am Anfang:** Raum starten, dazu je Raum auf Wunsch ein Preset anfahren und [Auto Tracking](#auto-tracking-1) einschalten.
- **Am Ende:** alles stoppen, auf Wunsch die Kameras in die Grundstellung fahren.

**Gut zu wissen**

- Ein Termin wirkt einmal am Anfang und einmal am Ende. Stoppst du den Raum dazwischen, bleibt er bis zum nächsten Termin aus.
- Klappt der Start nicht, versucht es das Programm etwa 10 Minuten lang weiter und zeigt den Grund.
- **Freie Tage:** An diesen Tagen beginnt nichts. Einen einzelnen Termin lässt du aus, indem du ihn anklickst.
- **Pausieren** hält den ganzen Zeitplan an, laufende Räume laufen weiter.
- Der PC muss an sein und darf nicht schlafen, und das Programm muss laufen. Im Hintergrund reicht.
- **Richtige Uhrzeit:** Der Zeitplan fragt beim Start und dann jede Stunde einen Zeitserver. Geht die Uhr des PCs falsch, schaltet er trotzdem zur richtigen Zeit und zeigt eine Warnung. Die Uhr des PCs ändert er nicht von selbst.
- **PC-Uhr stellen:** Der Knopf unten auf der Seite stellt die Uhr des PCs nach dem Zeitserver. Windows fragt dabei nach Admin-Rechten, also direkt am PC drücken.
- **Kein Internet?** Unten auf der Seite unter **Zeitserver** den Zeitserver eurer IT eintragen (NTP, UDP-Port 123). Ohne Antwort gilt die Uhr des PCs. Ist sie offensichtlich falsch, wartet der Zeitplan.
- Bediener sehen den Zeitplan, ändern können ihn nur Techniker.

##### iCal: Räume über einen Kalender starten

Der Zeitplan kann Termine aus jedem Kalender lesen, der einen geheimen iCal-Link anbietet.

1. **Zeitplan → iCal** öffnen und den Link einfügen.
2. Bei jedem Raum eintragen, welcher Text im Termin stehen muss, zum Beispiel `Seminarraum 1 mit Kameras`. Mehrere Texte mit Komma trennen. Leer heißt: Dieser Raum startet nie über iCal.
3. **Speichern.** Darunter siehst du, welche Termine der nächsten 4 Wochen einen Raum starten.

Steht der Text in Titel, Beschreibung oder Ort, startet der Raum zum Beginn und stoppt am Ende. Groß- und Kleinschreibung, Leerzeichen und Bindestriche sind egal. Unter **Mehr…** stehen je Raum Kameras aufwecken, Auto Tracking, Preset und Farbe.

- **Was übernommen wird:** nur Titel, Uhrzeit und dein Auslösertext, und nur von Terminen, in denen einer deiner Texte steht. Andere Termine, Beschreibungen, Orte und Teilnehmer werden weder gespeichert noch angezeigt.
- Der Kalender wird alle 5 Minuten geladen. Ohne Internet gilt der letzte Stand.
- Ganztägige Termine und Termine über 2 Tage starten nichts.
- Kalender-Termine tragen das Zeichen *iCal*. Auslassen und verlängern geht im Tracker, ändern nur im Kalender.

> **Tipp:** Nimm einen eigenen Kalender nur für den Tracker. Wer hineinschreiben darf, kann damit Räume starten.

**Nextcloud:** Die CalDAV-Adressen aus den Einstellungen gehen nicht, weil sie eine Anmeldung brauchen. So bekommst du den richtigen Link:

1. In der Nextcloud links einen eigenen Kalender anlegen, zum Beispiel „Tracker“.
2. Daneben auf den Stift oder das Teilen-Symbol klicken, dann bei **Link teilen** auf das **+**.
3. Auf die drei Punkte daneben → **Abonnement-Link kopieren**.

Der Link sieht so aus: `webcal://cloud.example.com/remote.php/dav/public-calendars/XXXXXXXX?export`. Bekommst du nur einen Link mit `/apps/calendar/p/XXXXXXXX`, ist das die Webseite; setze dann den Code in die Adresse oben ein. Gib den Link nicht weiter, denn damit lassen sich alle Termine dieses Kalenders lesen.

#### Statistik

**Redezeit** zeigt, wer wann und wie lange gesprochen hat, mit Zeitleiste je Tag. Jede Quelle zählt für sich:

| Quelle | Was gezählt wird |
|---|---|
| Deckenmikrofone | Zone, in der das Mikrofon den Sprecher ortet |
| Triangulation | Zone, geschätzt aus den Pegeln mehrerer Mikrofone |
| Dante, ATEM-Ton | Kanal, auf dem gesprochen wird, auch ohne Kamera |

Hören mehrere Quellen denselben Sprecher, zählt die Gesamtzeit nur einmal. „Im Bild“ zeigt, was wirklich live war. Die Simulation wird nie gezählt. Die Daten bleiben 120 Tage und lassen sich als CSV für Excel herunterladen.

Techniker können oben auf **Technik** umschalten (heute, letzte 7 oder 30 Tage):

| Bereich | Was er zeigt |
|---|---|
| Auf einen Blick | Anzahl der Störungen, Reaktion vom Sprechen bis zum umgeschalteten Bild, Anzahl der Umschaltungen, Laufzeit |
| Geräte | Antwortzeit, fehlende Antworten, Ausfälle und Fahrten pro Gerät. Steigt die Antwortzeit über die Tage, prüfe Kabel, Netzwerk und Gerät. |
| Störungen | Jede Warnung mit Beginn und Dauer |
| Unruhige Zonen | Zwischen welchen Zonen das Bild hin und nach weniger als 10 Sekunden zurück sprang. Sind es oft dieselben zwei, miss sie neu oder stelle eine Mindestzeit ein. |

Störungen und Gerätewerte werden ab Version 1.62.0 mitgeschrieben. Testmodus, gehaltene Zonen und Pausen zählen nicht zur Reaktion. Dante, ATEM-Ton und die Triangulation zählen ab Version 1.62.3 mit.

### Raum einrichten

#### Zonen

Eine Zone ist eine Stelle im Raum, an der gesprochen wird. Zu jeder Zone gehören Kameras mit Preset. Für die ganze Seite gibt es **ein** Speichern: Die Leiste unten erscheint, sobald etwas geändert ist.

**Zonen-Aufteilung:** 4 Zonen (Ecken), 5 (Ecken + Mitte), 6, 7 oder eine eigene Anzahl von 2 bis 12. Eine andere Anzahl löscht die Messungen; vorher wird `calib.json.bak` angelegt.

**Messen**

1. An die Stelle stellen und **Messen** drücken.
2. In normaler Lautstärke gleichmäßig weitersprechen (Standard 8 Sekunden).
3. Ergebnis ansehen. Bei „unruhig“ oder „keine Daten“ besser noch einmal messen.
4. **Messung übernehmen**, dann bei **+ Kamera** Kamera, Preset und Ausgänge eintragen.

Stoppe den Raum vorher, sonst fahren die Kameras beim Messen mit. **Jetzt auslösen** probiert eine Zone aus und schneidet dabei wirklich um.

**Werte pro Zone**

| Wert | Bedeutung |
|---|---|
| **Radius** | Wie weit jemand von der gemessenen Stelle entfernt sein darf. Wird beim Messen berechnet. |
| **Mindestzeit** | So lange bleibt die Zone mindestens im Bild. Gut für den Hauptredner. |
| **Priorität** | 0 bis 10. Eine höhere Zone übernimmt sofort. Beispiel: Moderator 10, Publikum 0. |
| **Mindest-Pegel** | Leiseres wird ignoriert, etwa Husten oder Stühlerücken. |
| **Ausgänge** | leer = Standard aus dem vMix-Bereich, `1` = Programm, `3+4` = Mix 3 und 4, `-` = nicht schalten. |

**Szenen:** Betriebsarten für den Raum. **Automatik** verfolgt die gewählten Zonen, **Feste Zone** zeigt immer dieselbe, **Pause** schaltet nichts. Ohne **vMix schalten** fahren nur die Kameras. Ist PiP eingerichtet, legst du je Szene auch fest, ob das **kleine Bild** in der Präsentation ein- oder ausgeschaltet wird oder unverändert bleibt. **Normal** nimmt das Ausschalten der vorigen Szene zurück. Im Testmodus ändert eine Szene das kleine Bild nicht.

**Bei Stille:** Spricht lange niemand (10 Sekunden bis 1 Stunde), fährt eine Kamera auf ein Preset, meist eine Totale. **Vorschlag** stellt die Stille-Schwelle passend ein.

**Bei Durcheinander:** Reden mehrere gleichzeitig oder schnell abwechselnd, zeigt der Tracker eine Totale, bis wieder einer allein spricht. Standardmäßig aus.

**Tracking:** Sperrzeit nach dem Umschalten, stabile Abfragen, Abfrage-Intervall und Messdauer. **TCC2-Elevation** ist nur wichtig, wenn jemand direkt unter einem Mikrofon steht; „Automatisch“ passt meistens.

#### Kameras

**Hinzufügen:** **NDI-Suche** oder **+ Kamera von Hand** mit IP-Adresse. Bei NDI-Kameras merkt sich das Programm den Namen und findet sie auch nach einer neuen IP-Adresse wieder.

**Verbindungsart**

| Art | Standard-Port | Für |
|---|---|---|
| BirdDog (REST + VISCA) | 52381 | BirdDog-Kameras. Presets laufen über Port 8080. |
| VISCA over IP UDP | 52381 | Sony, BirdDog, Lumens, AVer, Panasonic und andere |
| VISCA UDP ohne Header | 1259 | PTZOptics und andere |
| VISCA TCP | 5678 | PTZOptics und viele baugleiche Kameras |
| ONVIF | 80 | Minrray und viele IP-Kameras. Ohne Fokus-Steuerung. |
| Hikvision (ISAPI) | 80 | Hikvision-Kameras. Noch nicht an einer echten Kamera getestet. |
| vMix PTZ | – | Steuerung über vMix, auch virtuelles PTZ |

ONVIF und Hikvision brauchen Benutzer und Passwort der Kamera (Kamera bearbeiten). Das Passwort wird verschlüsselt gespeichert. Lehnt eine Hikvision-Kamera es ab, wartet das Programm 10 Minuten, damit die Kamera den Zugang nicht sperrt.

**Standby (BirdDog):** Auf der Kamera-Karte steht, ob die Kamera an ist. Der Knopf passt dazu: **Standby**, wenn sie läuft, **Aufwecken**, wenn sie schläft. Das Aufwecken dauert bis zu einer Minute. Steht dort „antwortet nicht“, kannst du **Aufwecken** trotzdem versuchen, manche Kameras schweigen im Standby.

**Steuern:** Pfeile, Zoom, Fokus und Tempo; Knopf gedrückt halten. Auf der Tastatur gehen die Pfeiltasten und `+` / `-`.

**Presets:** Klick fährt das Preset an. Mit **Speichern-Modus** speichert ein Klick die aktuelle Position. Sind die Presets um eins verschoben, **Preset 1 = VISCA 0** umstellen.

**Live-Vorschau:** kleines Livebild per NDI, RTSP, RTMP, HTTP oder ONVIF, höchstens zwei gleichzeitig. Es läuft nur, solange jemand zusieht.

**Tally:** Die Kamera leuchtet rot, solange sie live ist. Das geht mit BirdDog-X-Kameras (X1, X1 Ultra, MAX, X4 Ultra, X5 Ultra) und der P-Serie. Als live gilt standardmäßig Programm und Mix 2, beim ATEM M/E 1. Kameras ohne Tally werden übersprungen.

#### Mikrofone

Beim Hinzufügen den Typ wählen oder das Netz durchsuchen. **Alle testen** zeigt, ob jedes Mikrofon antwortet.

| Mikrofon | Was du vorher tun musst |
|---|---|
| **Sennheiser TCC2** | Nichts. Port 45 muss erreichbar sein. |
| **Sennheiser TCC M** | In Sennheiser Control Cockpit **Third party access** einschalten, ein Passwort setzen und es auf dieser Seite eintragen. Noch nicht an einem echten Gerät getestet. |
| **Shure MXA920 / 925 / 901** | Einmal **Sprecherposition einschalten** drücken. Port 2202 muss erreichbar sein. |

- **Blinken** zeigt, welches Mikrofon an der Decke gemeint ist (nicht beim TCC M).
- Ist ein Mikrofon stumm, bleibt die Kamera stehen. Beim TCC2 und TCC M gilt das auch, solange die Gegenseite spricht oder jemand in einem Ausschlussbereich des Mikrofons redet.
- **Shure Optimize Tracking** (ab Firmware 6.9): Das Reporter-Mikrofon wählen und einschalten, danach alle Zonen neu messen. Die Gruppe selbst richtest du in Shure Designer ein.

##### Mehrere Quellen in einem Raum

Deckenmikrofone, Dante und ATEM haben je einen Schalter und lassen sich zusammen benutzen. Auf der Karte **Tracking-Quellen** legst du die Reihenfolge fest: Die oberste Quelle, bei der gerade jemand spricht, bestimmt das Bild. Die **Übergabezeit** (3 s) verhindert, dass das Bild in kurzen Pausen springt.

#### Dante

Zeigt live den Pegel jedes Kanals und kann danach Kameras steuern.

1. **Gerät** wählen und **Starten**. Möglich sind die Dante Virtual Soundcard (DVS), ein Dante-Interface oder ein **AES67**-Stream direkt aus dem Netz. Für AES67 brauchst du keine DVS, es muss aber im sendenden Dante-Gerät eingeschaltet sein.
2. Die Kanäle in **Dante Controller** auf diesen PC legen.
3. Unter **Dante-Tracking** jedem Kanal Kamera und Preset geben, einschalten und speichern. Danach den Raum (neu) starten.

- Der Kanal, der gerade spricht, ist grün. Es zählt der lauteste über **Stille unter**, mit etwas **Vorsprung** und **Haltezeit**. Jeder Kanal kann eine eigene Schwelle bekommen.
- **vMix und Tracker auf demselben PC:** Die DVS auf **WDM** stellen und „DVS Receive · alle Kanäle“ wählen. Ein ASIO-Gerät gehört immer nur einem Programm.
- Unter Windows lassen sich auch Wiedergabegeräte messen, zum Beispiel „DVS Transmit · alle Kanäle“.

#### Triangulation

*BETA.* Schätzt mit mehreren normalen Mikrofonen (zum Beispiel Rode NT5), in welcher Zone gesprochen wird, und fährt ein Preset an. Es zählt vor allem, bei welchem Mikrofon der Beginn jeder Silbe am lautesten ankommt.

1. **Aufbau** wählen: **A · 4 Ecken** (in jeder Ecke ein Mikrofon) oder **B · Verteilt** (links, hinten, rechts).
2. Am Audio-Interface +48 V einschalten, alle Kanäle gleich weit aufdrehen und die automatische Pegelregelung ausschalten.
3. Jedem Mikrofon Gerät und Kanal geben. Position, Drehung und Feldgröße sollten ungefähr stimmen.
4. **Abgleich** machen. Bei verschiedenen Interfaces ist er Pflicht.
5. Zonen im Raster anklicken, Kamera und Preset zuordnen, dazu eine **Totale** für unklare Fälle.
6. Mit **Nur messen** ausprobieren, dann starten. **Mit dem Raum starten** koppelt sie an den Raum.

**Danach Person verfolgen** (Schalter bei jeder Zone, anfangs aus): Nach der Fahrt auf das Preset sucht [Auto Tracking](#auto-tracking-1) die Person, die der Bildmitte am nächsten ist, und folgt ihr.

- Das Preset so speichern, dass die Zone in der Mitte liegt und eine Person ganz ins Bild passt. Die Kamera braucht ein Bild (NDI oder Stream).
- Solange die Kamera jemandem folgt, wechselt sie die Zone erst, wenn woanders 3 Sekunden lang klar gesprochen wurde (einstellbar). Bei unklarem Ton bleibt sie bei der Person.
- Ist die Person länger weg, fährt die Kamera zurück auf das Preset der Zone.
- Falsche Person? Auf der Seite Auto Tracking die richtige im Bild anklicken. Das Handzeichen „aus“ gilt, bis die Kamera wieder in eine Zone geschickt wird.
- Grenzen, Tempo und Sperrbereiche kommen von der Seite Auto Tracking. Im Testmodus folgt die Kamera niemandem.

Weitere Einstellungen:

- **Schwelle:** höher = ruhiger, aber öfter Totale; niedriger = öfter eine Zone, aber auch öfter die falsche.
- **Laufende Person bevorzugen:** Sitzende bekommen das Bild erst, wenn die laufende Person eine Weile still war. Eingelernte Sitzplätze machen das genauer.
- **Simulation:** bis zu acht gedachte Personen, zum Ausprobieren ohne Mikrofone. Die Kameras bleiben stehen.
- Der gelbe Punkt ist nur eine Schätzung. Die Kameras richten sich nach der Zone. Hall und Lautsprecher machen das Ergebnis ungenauer.

#### Auto Tracking

*BETA.* Die Kamera folgt einer oder zwei Personen von selbst. Das Programm erkennt sie im Kamerabild, komplett auf diesem PC. Nötig sind ein Bild der Kamera (NDI oder Stream) und eine funktionierende Steuerung.

> **Rechner:** Auto Tracking braucht mindestens 6 Prozessorkerne (Richtwert), weil der PC laufend Personen im Bild sucht.

1. Kamera wählen und **Nur erkennen** drücken. Um die Personen erscheinen Rahmen, die Kamera bewegt sich noch nicht.
2. Stimmt die Erkennung, **Starten**.
3. Eine bestimmte Person verfolgen: im Bild anklicken. Noch einmal klicken gibt sie wieder frei.

| Einstellung | Wofür |
|---|---|
| **Wem folgen?** | Eine oder zwei Personen. Bei zweien zoomt die Kamera so, dass beide ins Bild passen. |
| **Immer die vordersten nehmen** | Wechselt zu der Person, die deutlich weiter vorne ist. Standardmäßig an. |
| **Mindestgröße** | Wer kleiner im Bild ist, wird nicht ausgewählt, zum Beispiel Publikum weit hinten. Anfangs aus. |
| **Bildgröße** | Ganzer Körper, halber Körper oder nah. Standard: Zoom nicht ändern. |
| **Ruhebereich** und **Tempo** | Größerer Ruhebereich und kleineres Tempo = ruhigeres Bild. |
| **Wenn niemand mehr da ist** | Stehen bleiben, Grundstellung oder ein Preset. |
| **Grenzen** | So weit darf die Kamera höchstens schwenken, neigen und heranzoomen. Geht nicht über vMix PTZ. |
| **Sperrbereiche** | Flächen im Bild, in denen niemand ausgewählt wird, zum Beispiel das Publikum. |
| **Handzeichen** | Rechte Hand über den Kopf = aus, linke Hand = wieder an. |
| **Bilder pro Sekunde** | Weniger = weniger Last für den PC. Kleiner stellen, wenn vMix auf demselben PC stockt. |

- Von Hand steuern, Presets, der Raum-Tracker, die Triangulation und das Lichtpult haben immer Vorrang. Danach macht Auto Tracking eine kurze Pause (8 s) und folgt dann weiter.
- War eine verfolgte Person weg, erkennt das Programm sie an der Kleidung wieder: angeklickte bis zu 10 Minuten lang, andere bis zu 20 Sekunden und nur, wenn **Immer die vordersten nehmen** aus ist. Es nutzt keine Gesichter und speichert nichts. Bei ähnlicher Kleidung rät es nicht.
- Fällt das Bild aus, bleibt die Kamera stehen.
- Fährt die Kamera in die falsche Richtung, **Schwenken umkehren** oder **Neigen umkehren** einschalten.

Grundlage: AVStream-Autotrack von Sergey Korneyev, Personenerkennung RTMO von OpenMMLab.

### Bildmischer und Technik

#### vMix

vMix ist freiwillig. Ohne vMix fahren nur die Kameras.

1. **Host / IP des vMix-PCs** eintragen und **Verbindung testen**. Der Port ist normalerweise 8088.
2. Jeder Kamera ihren vMix-**Input** und ihre **Ausgänge** geben: `1` = Programm, `2` bis `16` = Mix. Der Tracker liest selbst aus, welche Mixe es gibt.
3. **vMix mitschalten** einschalten und speichern.

| Einstellung | Bedeutung |
|---|---|
| **Übergang** | Cut, Fade und andere, auch Stinger 1 bis 4 aus vMix. |
| **Fahrzeit** | So lange braucht die Kamera zum Preset. Geschnitten wird erst danach (Standard 2,5 s). |
| **Live-Schutz** | Ist eine Kamera live und muss fahren, zeigt vMix so lange ein anderes Bild. |
| **Ausweich-Input** | Dieses Bild kommt beim Live-Schutz, zum Beispiel eine Totale. |
| **Hauptschalter** | Schaltet vMix für alle Räume auf einmal ab. |

Das vMix-Passwort wird verschlüsselt gespeichert und gilt nur auf diesem PC und für diesen Windows-Benutzer.

#### PiP & Logo

*BETA.* Zeigt die Kamera klein in einer Präsentation und blendet ein Logo ein. Braucht vMix.

**Einrichtung (nur Technik)**, drei Fragen und ein Speichern:

1. **Wo läuft deine Präsentation?** Den vMix-Input auswählen. Es geht jeder Input, der deine Folien zeigt: PowerPoint, Bildschirmaufnahme, NDI oder Capture-Karte. **Präsentation live halten:** Solange dieser Input live ist, schaltet der Tracker nicht auf eine Kamera um. Die Kameras fahren trotzdem ihre Presets an, und das kleine Bild wechselt weiter. Das geht zusammen mit Frage 2 an.
2. **Sprecher klein in der Präsentation zeigen?** Bei **Was soll zu sehen sein?** wählst du **Automatisch** (wechselt mit dem Sprecher), **Immer** einen vMix-Mix oder **Immer** eine bestimmte Kamera. Beim Mix schaltet der Tracker die Kameras auf diesem Mix, und das kleine Bild zeigt immer seinen Ausgang. Dafür muss auf der Seite vMix bei den Kameras dieser Mix als Ausgang eingestellt sein. Darunter gibst du jeder Kamera ihren vMix-Input. Das ist dieselbe Zuordnung wie auf der Seite vMix. **Beim Stoppen des Raums ausblenden** nimmt das kleine Bild weg, wenn der Raum von Hand oder vom Zeitplan gestoppt wird. Nach dem Start kommt eine feste Kamera sofort wieder, sonst mit dem nächsten Sprecher.
3. **Logo einblenden?** Es gibt zwei Wege:
   - **Titel mit Bildfeld:** Der Titel ist nur der Rahmen in vMix. Die Logos lädst du auf dieser Seite hoch und wechselst sie mit einem Klick.
   - **Fertiger Input**, der dein Logo schon zeigt: Der Tracker blendet ihn nur ein und aus.

Vorher wird nichts an vMix gesendet. Danach auf der Seite Position und Größe im Bild einstellen und das Logo hochladen (PNG oder JPG, höchstens 5 MB, bis zu 20 je Raum). Das dürfen auch Bediener. Auf die Präsentation umschalten machst du weiter selbst.

- **Kleines Bild AN / AUS:** Knopf auf dieser Seite, auf **Raum live** und in der Tablet-Ansicht, auch für Bediener. AUS bleibt aus, wenn der Sprecher wechselt; die Kameras fahren trotzdem ihre Presets an. AN zeigt sofort den aktuellen Sprecher oder die feste Kamera. Beim nächsten Start des Raums ist es wieder AN, außer die gewählte Szene schaltet es aus. Das geht auch über **Szenen** (Seite Zonen).
- **Andere Layer:** Das Bild auf der Seite zeigt auch die übrigen Layer der Präsentation mit Name, Größe und Position aus vMix. Das ist nur eine Ansicht, ändern kannst du sie in vMix. Sind mehrere Präsentationen ausgewählt, wechselst du die Ansicht mit den Knöpfen darüber.
- **Auflösung:** Die Pixelangaben auf der Seite beziehen sich immer auf 1920 × 1080. Für andere Auflösungen in vMix, zum Beispiel 2560 × 1440 oder 4K, rechnet der Tracker sie um. Stellst du die Auflösung in vMix um, sendet er Größe und Position beim nächsten Kamerawechsel neu. Sofort geht es mit **Erneut senden**.
- **Andere Präsentation:** Wählst du in der Einrichtung einen anderen Input, übernimmt das kleine Bild dort die eingestellte Größe und Position.
- **Übergang des Logos:** Das Logo kommt und geht mit dem Übergang, der in vMix am Overlay-Kanal eingestellt ist. Welcher Übergang läuft und wie lange er dauert, stellst du in vMix ein.
- **Greenscreen:** Ist der Rand des Bildes grün, macht der Tracker das Grün durchsichtig. Mit dem Schalter unter dem Logo schaltest du das aus oder ein. Bei einem fertigen Input stellst du stattdessen in vMix den Color Key ein.
- **vMix auf einem anderen PC:** Der Tracker überträgt das Bild nicht, er nennt vMix nur den Pfad. Gib dafür einen Ordner frei und trage ihn unter **Erweitert** in beide Ordner-Felder ein.

#### ATEM

1. **ATEM benutzen** einschalten, IP-Adresse eintragen oder **Suchen**, dann speichern.
2. Jeder Kamera ihren **ATEM-Eingang** geben. Das braucht das Tally.

- **Live:** Programm- und Vorschau-Tasten, CUT, AUTO, Pegel aller Eingänge, Stream starten und stoppen. Ein Videobild gibt es nicht, das sendet der ATEM nicht über das Netz.
- **ATEM-Tracking:** Jeder Tonkanal des ATEM bekommt eine Kamera mit Preset, einen ATEM-Eingang für feste Kameras oder beides. Bei beidem fährt erst die Kamera, 1,5 s später schaltet der ATEM. Übergang: AUTO oder CUT.
- Der **Hauptschalter** trennt den ATEM für alle Räume.
- Stream-Adresse und Stream-Schlüssel werden nie angezeigt oder gespeichert.

#### Art-Net

Ein Lichtpult steuert den Tracker. Er empfängt DMX über Art-Net (UDP-Port 6454).

1. **Art-Net empfangen** einschalten.
2. **Pulte suchen** und auswählen, auf wen der Tracker hören soll. Ohne Auswahl hört er auf alle.
3. **+ Zuordnung** anlegen, **Lernen** drücken und am Pult den Regler bewegen. Der Kanal trägt sich ein.
4. Aktion wählen: Szene, Zone auslösen, Kamera-Preset, ATEM-Input auf Programm, Raum starten oder stoppen, oder Zone halten bzw. Testmodus, solange der Kanal an ist.

Ein Kanal gilt ab 55 % als an und unter 45 % als aus. Fällt das Pult aus, ändert sich nichts. Alles gilt sofort.

### Zugriff und Fernsteuerung

#### Weboberfläche

Dieselben Seiten wie im Programmfenster, für PC, Tablet und Handy im lokalen Netz. Auf dem Handy ist das Menü unten, alle weiteren Seiten stehen unter **Mehr**.

**Einschalten:** Seite **Web & API** → **Weboberfläche einschalten** → Techniker-PIN vergeben (4 bis 12 Ziffern) → speichern. Dann die angezeigte Adresse im Browser öffnen, zum Beispiel `http://192.168.10.5:8099`. Fragt Windows nach der Firewall, für **private Netzwerke** erlauben.

| Rolle | Darf |
|---|---|
| **Techniker** | Alles, außer dem Admin-Bereich. Den gibt es nur im Programmfenster. |
| **Bediener** | Ansehen, Szene wechseln, Zone halten, PiP und Logo bedienen. Keine Einstellungen. |
| **Raum-Bediener** | Nur einen Raum: ansehen, starten und stoppen, Szene, Zone halten, Testmodus, ATEM bedienen. |

- Für jede Rolle gibt es einen **QR-Code** und einen Direktlink zum Anmelden ohne PIN. **Neu erzeugen** macht den alten ungültig.
- Die PIN für Raum-Bediener gilt pro Raum: erst den Raum wählen, dann die PIN setzen.
- Unter **Netzwerkkarte** kannst du den Zugriff auf ein Netz beschränken.

**Sicherheit:** Zugriff nur aus dem lokalen Netz. PINs werden nur als Prüfwert gespeichert. Nach 3 falschen PINs ist die Anmeldung 30 Sekunden gesperrt. Eine Anmeldung gilt 8 Stunden. Die Verbindung ist unverschlüsselt (HTTP), also nur in einem vertrauenswürdigen Netz benutzen.

Nur die Weboberfläche ohne Fenster startet `DigihubTracker.exe --web`.

#### Stream Deck, Companion, Q-SYS und Crestron

Auf der Seite **Hilfe** gibt es fertige Vorlagen. Vorher die **API-Steuerung** auf der Seite **Web & API** einschalten.

- **Bitfocus Companion und Elgato Stream Deck:** Raum und Gerät wählen, Datei herunterladen und importieren. Alle Tasten sind fertig, samt Adresse und Schlüssel. Gib die Datei deshalb nicht weiter.
- **Q-SYS:** fertiges Lua-Skript für einen Text Controller. Den API-Schlüssel trägst du in Q-SYS ein.
- **Crestron (Beta):** fertiges SIMPL+-Modul zum Kopieren. In SIMPL Windows unter **File → New → New SIMPL+ Module** einfügen, übersetzen, in das Programm ziehen und bei `ApiKey` den API-Schlüssel eintragen. Die Tasten legst du in Crestron Construct an und verbindest sie in SIMPL mit den Signalen des Moduls. Construct selbst gestaltet nur das Touchpanel. Nötig ist ein Prozessor der 3er- oder 4er-Serie im selben Netz.

#### Remote MIDI

MIDI-Pulte (Akai APC mini mk2) an Rechnern in den Räumen steuern den Tracker über das Netzwerk und zeigen seinen Zustand. Am Rechner im Raum läuft dafür das eigenständige Programm **DigiHub Tracker Remote Midi Tool** (früher DigiHub Pult). Jedes Pult gehört zu genau einem Raum und kann nur diesen schalten. Was die Tasten machen, stellst du im Tracker ein; Änderungen sind nach spätestens 3 Sekunden auf dem Pult und schalten im Raum nichts.

**Einrichten**

1. Im Admin-Bereich das Modul **Remote MIDI** einschalten. Es ist am Anfang immer aus, auch nach einem Update.
2. Auf der Seite **Web & API** die **API-Steuerung** einschalten.
3. Seite **Remote MIDI** → **+ Neues Pult** → Name und Raum wählen. Die Seite zeigt immer nur die Pulte des oben gewählten Raums.
4. IP, Port und Schlüssel am Rechner im Raum im Tool eintragen. Der Schlüssel wird nur einmal angezeigt. Für Linux und Raspberry Pi kannst du die Angaben als Datei laden. Sie heißt wie das Pult, zum Beispiel `raum201-regie-akai-rmidi-config.json`: `sudo sh install.sh raum201-regie-akai-rmidi-config.json`, danach die Datei löschen.

| Funktion | Wirkung und Anzeige |
|---|---|
| **Start** | Startet den Raum. Hell, solange er läuft. |
| **Stopp** | Stoppt den Raum. Die Taste muss 1 Sekunde gehalten werden. |
| **Szene** | Wechselt die Szene. Hell = gewählt. |
| **Zone halten** | Hält die Zone fest. Blinkt = gehalten, hell = gerade geschaltet. |
| **Frei** | Lässt die gehaltene Zone los. |
| **vMix** | Löst eine Funktion im vMix dieses Raums aus, siehe unten. |
| **Kleines Bild (PiP)** | Blendet das kleine Bild ein oder aus, wie der Knopf im Tracker. Hell = an. PiP muss für den Raum eingerichtet sein. |
| **Meldung: Fehler** | Blinkt (rot), wenn Mikrofon, Kamera, vMix oder eine andere Quelle ausfällt oder der Raum nicht mehr von selbst startet. |
| **Meldung: Warnung** | Blinkt (gelb), wenn eine Verbindung langsam ist, das Mikrofon stumm ist oder die gehaltene Zone nicht eingerichtet ist. |
| **Meldung: Raum endet gleich** | Blinkt (blau), bevor der Zeitplan den Raum ausschaltet. Standard 5 Minuten, je Taste 1 bis 60. Nur mit Termin im Zeitplan oder iCal. |

- Das Pult meldet selbst, welches Gerät es ist. Die Seite zeigt dann sein Aussehen und merkt es sich. Eine eigene Ansicht gibt es bisher für das Akai APC mini mk2, andere Geräte erscheinen als einfaches Tastenfeld mit den Tasten, die sie wirklich haben.
- **Live-Werte** zeigen jeden Druck und jede Faderbewegung auf der Seite, mit den MIDI-Werten.
- **Lernen:** Auf **Lernen** klicken und am Pult eine Taste drücken oder einen Fader bewegen. Die Seite wählt sie aus, und du stellst die Funktion ein. Solange schaltet das Pult im Raum nichts. Es endet mit **Lernen beenden**, beim Verlassen der Seite oder nach 1 Minute ohne Druck.
- **vMix-Tasten:** Wähle, was vMix tun soll: Input live oder in die Vorschau, Schnitt, Blende, Schwarz, Overlay 1 bis 4, Input, Master oder Bus A bis G stumm, Aufnahme, Stream, Wiedergabe oder ein Skript. **Eigene Funktion** nimmt jeden anderen Funktionsnamen aus der vMix-Liste, bei Bedarf mit Input und Wert.
  - Die Taste ist hell, solange die Funktion an ist. Bei Schnitt, Blende, Skripten und eigenen Funktionen kann sie das nicht zeigen. Dunkel heißt: vMix antwortet nicht oder der Input fehlt.
  - Aufnahme und Stream müssen 1 Sekunde gehalten werden.
  - vMix muss für den Raum eingerichtet sein (Seite **vMix**). Läuft das Tracking, kann es das Bild beim nächsten Sprecher wieder umschalten.
- **Fader** können Lautstärken in vMix stellen: Fader anklicken und unter **Set Level für** den **Master**, **Bus A** bis **G** oder einen einzelnen Input wählen. **Höchstens** begrenzt die Lautstärke. Ab Werk ist kein Fader belegt, auch die Startbelegung ändert daran nichts.
- Damit der Ton nicht springt, greift ein Fader erst, wenn er die Lautstärke in vMix erreicht hat. Die Seite zeigt, ob er noch wartet. Dafür muss das Pult-Programm im Raum Fader unterstützen.
- **Verschieben:** Über dem Pult auf **Verschieben** klicken und eine Taste oder einen Fader auf den neuen Platz ziehen. Oder erst die Taste und dann den neuen Platz anklicken. Ist der Platz belegt, tauschen beide. Es gilt nach dem Speichern.
- **Randtasten:** Beim Akai APC mini mk2 sind auch die 8 Tasten rechts (grün) und die 8 unten (rot) belegbar. Ihre Farbe ist fest, und sie sind dunkel, bis ihre Funktion an ist.
- **Schutz der LEDs:** Drückt niemand etwas und ändert sich im Raum nichts, werden die Lampen nach 5 Minuten schwach und gehen nach 60 Minuten aus. Beide Zeiten sind je Pult einstellbar, auch auf **nie**. Fehler, Warnung und Raum endet gleich blinken weiter. Sind die Lampen aus, weckt der erste Druck das Pult nur auf und schaltet nichts.
- Live-Werte, Lernen, Randtasten und Dimmen brauchen im Raum Version 1.5.0 oder neuer des Tools.
- Die Farben sind je Taste wählbar. Meldetasten sind sonst dunkel, und Drücken schaltet nichts.
- Blinkt das **ganze Feld rot**, hat das Pult keine Verbindung zum Tracker. Blinkt es **lila**, ist der Schlüssel falsch oder das Pult gesperrt.
- Gibt es eine Szene oder Zone nicht mehr, bleibt die Taste dunkel und die Seite zeigt einen Hinweis.
- **Sperren** und **Neuer Schlüssel** wirken sofort. Eine wiederhergestellte Sicherung schaltet gesperrte oder gelöschte Pulte nicht wieder frei.
- Die Seite sehen nur Techniker. Die Verbindung ist nicht verschlüsselt (HTTP), nutze sie also nur in einem Netz, dem du vertraust.

#### API-Steuerung

Jeder Taster, der eine Webadresse aufrufen kann, steuert einen Raum (GET oder POST), zum Beispiel ein Shelly.

**Einschalten:** Seite **Web & API** → **API-Steuerung einschalten**. Dabei entsteht ein Schlüssel; ein Klick darauf zeigt ihn. **Neuen Schlüssel erzeugen** macht alle alten Adressen ungültig. Auf Wunsch bekommt die API einen eigenen Port und eine eigene Netzwerkkarte.

```
http://<PC>:<port>/remote/<raum>/<befehl>?key=<schlüssel>
```

Der Schlüssel geht auch als Header `X-API-Key`. Fertige Adressen stehen auf der Seite **Raum live** (Karte **API-Befehle**) und ohne Schlüssel in der Datei `api_steuerung.txt` im Datenordner.

| Befehl | Wirkung |
|---|---|
| `start` / `stop` / `toggle` | Raum starten, stoppen oder umschalten. |
| `status` | Zustand als JSON (läuft, Zone, Szene, Testmodus, Ruhe-Position, Anzahl Warnungen). Mit `&format=text` nur `running` / `stopped`. |
| `scene/<Name oder ID>` | Szene umschalten. `scene` ohne Name listet alle Szenen und die aktuelle. |
| `hold/<zone>` | Zone halten, optional `&minutes=15` (1–1440). |
| `release` | Gehaltene Zone freigeben. |
| `test/on`, `test/off`, `test/toggle` | Testmodus, optional `&minutes=` (1–480). |

- `scene`, `hold`, `release` und `test` gehen auch bei gestopptem Raum und gelten dann ab dem nächsten Start.
- Ein zweites `start`, `stop` oder `toggle` innerhalb von 1,5 s wird ignoriert.
- Jeder Befehl steht in `events.log`, der Schlüssel nie.

| Code | Bedeutung | Typische Ursache | Was tun |
|---|---|---|---|
| `200` | OK | Befehl ausgeführt (oder Status geliefert). | – |
| `400` | Ungültige Anfrage | Zone gibt es nicht (`hold/9`) oder ist keine Zahl (`hold/abc`); ungültige Minuten (`minutes=abc`, 0, negativ, zu groß); unbekannte Test-Aktion (`test/vielleicht`). | Zonennummer, Minuten (Test 1–480, Halten 1–1440) und Schreibweise des Befehls prüfen. |
| `403` | Schlüssel falsch | Schlüssel fehlt, ist vertippt oder wurde mit **Neuer Schlüssel** ersetzt. | Aktuellen Schlüssel auf der Seite **Web & API** kopieren (verschwommenen Schlüssel anklicken). |
| `404` | Nicht gefunden | Unbekannter Raum oder unbekannte Szene. | Schreibweise von Raum und Szene prüfen; `scene` ohne Name listet alle Szenen. |
| `429` | Gesperrt | 5 falsche Schlüssel hintereinander: Die API ist 60 Sekunden gesperrt. | 60 s warten, dann mit dem richtigen Schlüssel senden. |

### System

#### Netzwerk-Scan

Sucht Geräte im Netz und erkennt Sennheiser- und Shure-Mikrofone, BirdDog-Kameras, vMix und ATEM. Netzwerkkarte wählen oder ein Netz eintragen (zum Beispiel `192.168.10.0/24`, höchstens 1024 Adressen) und starten.

#### Sicherung

- **Sicherung erstellen** packt alle Räume, Messungen und Einstellungen in eine ZIP-Datei, ohne Logs.
- **Wiederherstellen** ersetzt alle Räume und Einstellungen. Der jetzige Stand wird vorher automatisch gesichert.
- Passwörter und der API-Schlüssel gelten nur auf dem PC, auf dem sie gespeichert wurden. Auf einem anderen PC neu eingeben.

#### Updates

Das Programm sucht bei jedem Start und dann alle 24 Stunden nach einer neuen Version. Gibt es eine, wird der Knopf **Update** grün. **Installieren** lädt sie, prüft die Prüfsumme und startet das Setup. Danach laufen Räume und Fenster von selbst weiter, und das Programm zeigt einmal, was neu ist.

#### Protokoll und Debug

Die Seite **Protokoll** zeigt die Log-Dateien live, mit Filter.

| Datei | Inhalt |
|---|---|
| `tracker.log`, `run.log` | Der laufende Raum: Zonenwechsel, Presets, Umschalten, Fehler |
| `ui.log` | Was im Programm für diesen Raum gemacht wurde |
| `events.log` | Wichtige Aktionen aller Räume: Anmeldungen, Änderungen, API, Zeitplan |
| `app.log` | Programm allgemein |
| `camera.log`, `vmix.log`, `atem.log`, `dante.log`, `artnet.log`, `triang.log`, `autotrack.log` | Je ein Bereich, für die Fehlersuche |

**Debug** schaltest du oben ein: aus → `-v` (jede Messung und jeder Befehl) → `-vv` (auch Rohdaten). Die Seiten der Geräte zeigen dann eine Karte **Diagnose** mit Antwortzeiten, **Jetzt messen** und **Route prüfen**. Das Programm ändert Netzwerk-Routen nie selbst. Debug gilt, bis das Programm geschlossen wird.

#### Admin-Bereich

Nur im Programmfenster oder im Terminal, geschützt mit der System-PIN. Nach 3 falschen PINs ist die Eingabe 30 Sekunden gesperrt.

**Module:** Hier schaltest du ganze Teile ab, die du nicht brauchst: vMix, PiP & Logo, ATEM, Dante, Triangulation, Auto Tracking, Art-Net, Zeitplan und Remote MIDI. Ein ausgeschaltetes Modul verschwindet aus dem Menü und läuft nicht, seine Einstellungen bleiben. Auch sein Name, seine Felder und Hinweise verschwinden von allen anderen Seiten. Nur Hilfe, Changelog, diese Schalter und der Inhalt der Protokolle nennen es noch. Es wirkt sofort. PiP & Logo braucht vMix. Nach einer Neuinstallation sind PiP & Logo, ATEM, Dante und Triangulation aus; bei Bedarf hier einschalten. Ein Update ändert nichts. Remote MIDI ist immer aus, bis du es hier einschaltest, weil es einen Zugang im Netzwerk öffnet. Dieselben Schalter stehen in `modules.json` im Datenordner.

**Wartung** (nur im Programmfenster, ganz unten auf der Seite) zeigt, wie viel Speicher der Datenordner belegt, aufgeteilt in Räume und Einstellungen, Logs, Sicherungen und Zwischenspeicher des Fensters. Darunter sind drei Knöpfe:

- **Neu starten** beendet das Programm und startet es neu. Laufende Räume stoppen kurz und starten danach wieder.
- **Logs löschen** leert alle Protokolldateien. Laufende Räume laufen weiter, nur ihre `run.log` bleibt, bis sie gestoppt sind.
- **Alle Daten löschen** setzt das Programm auf Anfang zurück: Räume, Messungen, Zeitpläne, Einstellungen, PINs, QR-Codes, API-Schlüssel und Statistik. Vorher wird eine Sicherung angelegt (`Automatisch_vor_Loeschen_…`), die du unter **Sicherung** zurückholen kannst. Sicherungen und Logs bleiben. Beende vorher andere Tracker-Prozesse auf dem PC, zum Beispiel den vom Windows-Start.

**Experten-Einstellungen** gelten für alle Räume. Falsche Werte können das Tracking unbrauchbar machen.

| Einstellung | Standard | Bereich |
|---|---|---|
| Messdauer pro Punkt (s) | 8 | 1–60 |
| Abfragen pro Sekunde beim Messen | 4 | 1–20 |
| Kleinster Zonenradius (°) | 8 | 1–90 |
| Größter Zonenradius (°) | 45 | 1–180 |
| Zonenradius ohne Nachbarpunkt (°) | 20 | zwischen kleinstem und größtem |
| Zonen-Toleranz (x Radius) | 1,25 | 1–2. Größer = keine Lücken zwischen Zonen, 1 = streng. |
| Zonen-Hysterese (°) | 3 | 0–20. Größer = ruhiger an Zonengrenzen. |
| Abfrage-Intervall der Mikrofone (s) | 0,25 | 0,05–5 |
| Gleiche Zone so oft in Folge → umschalten | 3 | 1–50 |
| Sperrzeit nach einem Umschalten (s) | 5 | 0–600 |
| Watchdog: Neustarts in 10 min, dann aufgeben | 5 | 0–20 (0 = aus) |

Räume mit eigenen Werten in `room.json` haben Vorrang.

**Dateien:** Kalibrierung und Logs lassen sich woanders ablegen, zum Beispiel unter `D:\Logs\DigiHub\{room}\tracker.log`. Platzhalter sind `{data}` (Datenordner), `{room}` (Raumname) und `{room_dir}` (Raumordner). Laufende Räume nutzen neue Pfade erst nach einem Neustart.

### Nachschlagen

#### So funktioniert das Tracking

1. Der Tracker fragt alle Mikrofone 4-mal pro Sekunde, woher gesprochen wird.
2. Die nächste Zone gewinnt. An Zonengrenzen bleibt die aktuelle Zone, bis eine andere deutlich näher ist.
3. Wird dieselbe Zone 3-mal hintereinander erkannt, schaltet er um.
4. Die Kameras fahren auf ihre Presets. Ist eine davon gerade live, zeigt vMix solange ein anderes Bild (Live-Schutz).
5. Nach der Fahrzeit wird auf die neue Kamera geschnitten.
6. Danach wartet er mindestens 5 Sekunden (Sperrzeit) bis zum nächsten Umschalten. Nur eine Zone mit höherer Priorität darf früher.

Zone halten, feste Zone und Pause gehen immer vor. Änderungen an Einstellungen übernimmt ein laufender Raum nach etwa 2 Sekunden.

#### Kommandozeile

Alle Optionen gehen mit `DigihubTracker.exe` und mit `python digihub_tracker.py`.

| Option | Beschreibung |
|---|---|
| *(keine)* | Programmfenster öffnen (Terminal, falls kein Fenster möglich ist) |
| `--window` / `--tui` | Programmfenster / Terminal-Oberfläche erzwingen |
| `--room <name>` | Diesen Raum direkt öffnen |
| `--room <name> --run` | Einen Raum ohne Oberfläche ausführen |
| `--autostart` | Alle fertigen Räume mit Autostart starten |
| `--autostart --watch` | Dasselbe und abgestürzte Räume neu starten |
| `--boot` | Das, was **Mit Windows starten** aufruft |
| `--web` | Nur die Weboberfläche starten |
| `--web-port <port>` | Mit `--web`: anderer Port für diesen Aufruf |
| `--list` | Status aller Räume |
| `--ndi-scan` | NDI-Quellen suchen |
| `--autotrack-test` | Prüfen, ob die Personenerkennung läuft |
| `--test-crypto` | Prüfen, ob die Passwort-Verschlüsselung geht |
| `--check-update` / `--update` | Nach Updates suchen / Update installieren |
| `--data-dir <ordner>` | Anderer Datenordner für diesen Aufruf |
| `-v` / `-vv` | Mehr Details in Konsole und Log |
| `--version` / `-h` | Version / Hilfe |

#### Terminal-Oberfläche

Für PCs ohne Fenster oder zum Arbeiten über die Konsole: `--tui` oder Startmenü → **Terminal-Oberfläche**. Sie kann Räume anlegen, messen und bedienen. Triangulation, Auto Tracking, PiP & Logo, Art-Net und den Zeitplan richtest du im Fenster oder Browser ein.

In der **Raumübersicht**: `Enter` öffnen, `s` starten, `x` stoppen, `a` Autostart, `o` Logs, `d` löschen, `q` beenden.

In einem **Raum**:

| Taste | Aktion | Taste | Aktion |
|---|---|---|---|
| `r` | Zurück zu den Räumen | `t` | Tracker-Überwachung |
| `z` | Zonen | `s` | Netzwerk-Scan |
| `c` | Kameras und Mikrofone | `l` | Live-Ansicht |
| `m` | vMix | `o` | Logs |
| `k` | Kalibrieren | `v` | Debug umschalten |
| `p` | Start / Stopp | `e` | Admin |
| `j` | PTZ-Steuerung | `b` | Sicherung |
| `x` | Szenen, Halten, Testmodus, Tally | `h` | Hilfe |
| `g` | Sprache | `q` | Beenden |

#### Dateien und Ordner

Alle Daten liegen im **Datenordner**, getrennt vom Programm:

| System | Standard |
|---|---|
| Windows | `%LOCALAPPDATA%\DigiHub Tracker` |
| macOS | `~/Library/Application Support/DigiHub Tracker` |
| Linux | `~/.local/share/DigiHub Tracker` |

Bis Version 1.63.8 hieß der Ordner `TCCBirdDogTrack`. Der Tracker benennt ihn beim ersten Start einmal um, es geht nichts verloren. Läuft noch ein alter Tracker, passiert das beim nächsten Start. Danach finden Versionen vor 1.63.9 die Daten nicht mehr.

Ändern: Terminal-Oberfläche → Optionen → **Speicherort**, alle Räume vorher stoppen.

```
settings.json, admin.json     Sprache, Experten-Einstellungen
modules.json                  Module an/aus
webremote.json                Weboberfläche und API (PINs nur als Prüfwert, Schlüssel verschlüsselt)
api_steuerung.txt             Alle API-Adressen, ohne Schlüssel
vmix_global.json              vMix-Hauptschalter
atem_global.json              ATEM-Hauptschalter
artnet.json                   Art-Net
pulte.json                    Remote MIDI
schedule.json                 Zeitplan: Termine und freie Tage
schedule_state.json           Zeitplan: was schon erledigt ist
schedule_ical.json            iCal-Link (verschlüsselt) und Texte der Räume
schedule_ical_cache.json      Zuletzt geladene Kalender-Termine
clock.json                    Zeitserver und zuletzt geprüfte Uhrzeit
update.json                   Update-Quelle (freiwillig), auch ein zweiter Server
logs/                         Log-Dateien, je Raum ein Unterordner
backups/                      Sicherungen
rooms/<raum>/
  room.json                   Geräte und Einstellungen des Raums
  zones.json, calib.json      Zonen und Messungen
  plan.json, plan_image.*     Grundriss
  stats/                      Statistik, eine Datei pro Tag
rooms_geloescht/              Gelöschte Räume
```

#### Einstellungen in room.json

Fast alles lässt sich im Programm einstellen. Diese Schlüssel sind für die Feinabstimmung in `rooms/<raum>/room.json`.

| Schlüssel | Standard | Beschreibung |
|---|---|---|
| `tcc2_hosts` | – | TCC2-Mikrofone: `{"name": "IP"}` |
| `cameras` | – | Kameras: `{"name": "IP"}` |
| `camera_ndi` | – | NDI-Name pro Kamera, für den IP-Abgleich |
| `camera_ptz` | BirdDog | PTZ-Einstellungen pro Kamera (siehe unten) |
| `autostart` | `true` | Raum automatisch starten |
| `manual_stop` | `false` | Wird automatisch gesetzt, wenn der Raum von Hand gestoppt wird |
| `poll_interval` | Admin | Sekunden zwischen zwei TCC2-Abfragen (überschreibt den Admin-Wert) |
| `stable_polls` | Admin | Wie oft hintereinander dieselbe Zone erkannt werden muss (überschreibt den Admin-Wert) |
| `cooldown_sec` | Admin | Sperrzeit nach einem Umschalten (überschreibt den Admin-Wert, wird im vMix-Bereich gesetzt) |
| `calib_seconds` | Admin | Messdauer pro Punkt (überschreibt den Admin-Wert) |
| `birddog_api` | `"rest"` | `"rest"` = BirdDog-REST-API (Port 8080), `"legacy"` = älterer GET-Aufruf |
| `tcc2_protocol` | `"ssc"` | `"ssc"` = Sennheiser Sound Control (Port 45). `"http"` liest stattdessen `tcc2_url` (nur für Sonderfälle). |
| `tcc2_port` | `45` | SSC-Port des TCC2 |
| `tcc2_timeout` | `2.0` | Zeitlimit einer TCC2-Abfrage in s |
| `tcc2_elevation` | `"auto"` | `"auto"` (aus der Kalibrierung), `"down0"` (0° = direkt unter dem Mikro), `"down90"` (90° = direkt unter dem Mikro). Wird auf der Web-Seite Zonen eingestellt. |
| `subnet` | auto | Subnetz für die TCC2- und vMix-Suche, zum Beispiel `"192.168.10.0/24"` |
| `ndi.scan_seconds` | `5.0` | Dauer des NDI-Scans |
| `ndi.extra_ips` | `""` | Zusätzliche IPs für die NDI-Suche in anderen Subnetzen, kommagetrennt |
| `ndi.groups` | `""` | NDI-Gruppen (leer = Standard „public“) |
| `ndi.lib_path` | `""` | Fester Pfad zur NDI-Bibliothek |
| `ndi.use_sdk` | `true` | NDI-Runtime für die Suche verwenden |
| `ndi.use_mdns` | `true` | mDNS verwenden, wenn die NDI-Runtime fehlt |
| `ndi.camera_patterns` | `["birddog"]` | Namensteile, an denen eine NDI-Quelle als BirdDog-Kamera erkannt wird |

**vmix**

| Schlüssel | Standard | Beschreibung |
|---|---|---|
| `host`, `port` | `""`, `8088` | Adresse von vMix |
| `user`, `password_enc` | – | Login. Das Passwort nur über die Oberfläche setzen (es wird verschlüsselt gespeichert). |
| `enabled` | `true` | vMix beim Zonenwechsel umschalten |
| `transition` | `"Cut"` | Übergang (siehe vMix-Umschaltung) |
| `duration` | `500` | Dauer des Übergangs in ms |
| `live_protect` | `true` | Live-Schutz |
| `fallback_input` | `""` | Ausweich-Input für den Live-Schutz |
| `default_travel` | `2.5` | Fahrzeit in s, wenn für die Kamera nichts eingetragen ist |
| `cameras` | – | `{"cam": {"input": "2", "mixes": [1, 3], "travel": 2.5}}`. `mixes`: 1 = Programm, 2–16 = Mix 2–16 |

**camera_ptz** (pro Kamera)

| Schlüssel | Beschreibung |
|---|---|
| `protocol` | `"birddog"`, `"visca_udp"`, `"visca_raw_udp"`, `"visca_tcp"`, `"onvif"`, `"hikvision"` oder `"vmix"` |
| `port` | VISCA-Port (Standard je nach Protokoll) |
| `address` | VISCA-Adresse 1–7 |
| `preset_offset` | `1` = Preset 1 ist VISCA 00 |
| `input` | vMix PTZ: vMix-Input der Kamera |
| `virtual_inputs` | vMix PTZ: virtuelle Inputs für Preset 1, 2, … |

Beispiel:

```json
{
  "room": "Seminar1",
  "tcc2_hosts": { "tcc2_1": "192.168.10.51" },
  "cameras": { "cam_vorne": "192.168.10.61", "cam_hinten": "192.168.10.62" },
  "camera_ndi": { "cam_vorne": "BIRDDOG-P200 (CAM)" },
  "camera_ptz": { "cam_hinten": { "protocol": "visca_tcp", "port": 5678, "address": 1 } },
  "autostart": true,
  "stable_polls": 4,
  "cooldown_sec": 8.0,
  "vmix": {
    "host": "192.168.10.20", "port": 8088, "enabled": true,
    "transition": "Fade", "duration": 500, "live_protect": true,
    "cameras": {
      "cam_vorne":  { "input": "2", "mixes": [1] },
      "cam_hinten": { "input": "3", "mixes": [1, 3], "travel": 3.0 }
    }
  },
  "ndi": { "extra_ips": "192.168.20.61" }
}
```

Alternativ kann die Umgebungsvariable `NDI_LIB_PATH` auf die NDI-Bibliothek zeigen.

#### Fehlerbehebung

| Problem | Lösung |
|---|---|
| **Raum startet nicht** | Auf der Raumkarte steht, was fehlt. Benutzt ein anderer laufender Raum dieselbe Kamera? Sonst **Protokoll** → `run.log` ansehen. |
| **Kamera bewegt sich nicht** | Seite **Kameras** → **Verbindung testen**. Stimmen IP, Port und Verbindungsart? Ist VISCA over IP in der Kamera an? |
| **Raum läuft, aber nichts schaltet** | Steht die Szene auf Pause? Ist eine Zone gehalten oder der Testmodus an? Oben in der Leiste nachsehen. |
| **Presets um eins verschoben** | Bei der Kamera **Preset 1 = VISCA 0** umstellen. |
| **NDI-Suche findet nichts** | NDI 6 Runtime installiert? Kamera im selben Netz? Sonst die IP bei der NDI-Suche dazuschreiben. |
| **Mikrofon liefert keine Daten** | Seite **Mikrofone** → **Alle testen**. TCC2 braucht Port 45, TCC M Port 443, Shure Port 2202. |
| **Shure: keine Richtung** | **Sprecherposition einschalten** drücken. |
| **Falsche Zone** | Zone neu messen und ruhig stehen. Zwei Zonen zu nah beieinander? |
| **Direkt unter dem Mikrofon springt die Zone** | Aufteilung mit Mitte wählen (5 oder 7 Zonen) und die TCC2-Elevation prüfen. |
| **Schaltet zu nervös oder zu langsam** | Sperrzeit und stabile Abfragen auf der Seite **Zonen** ändern. |
| **vMix schaltet nicht** | Hauptschalter an? **vMix mitschalten** an? Hat die Kamera Input und Ausgang? |
| **vMix schneidet zu früh** | **Fahrzeit** der Kamera erhöhen. |
| **Zuschauer sehen Kamerafahrten** | **Live-Schutz** einschalten und einen Ausweich-Input wählen. |
| **ATEM verbindet nicht** | Hauptschalter an? IP richtig? Mit Debug **Route prüfen**. |
| **Dante-Gerät fehlt** | DVS gestartet? Filter **nur Dante** ausschalten, um alle Geräte zu sehen. |
| **Auto Tracking folgt dem Falschen** | Die richtige Person anklicken, einen Sperrbereich zeichnen oder die Mindestgröße erhöhen. |
| **Auto Tracking ruckelt** | Tempo kleiner, Ruhebereich größer. |
| **Zeitplan startet nicht** | Ist er pausiert oder der Tag frei? War der PC an und das Programm offen? Gibt es eine Warnung zur PC-Uhr? Beim Termin steht der Grund. |
| **iCal findet keinen Termin** | Steht der Text wirklich im Termin? Hat er eine Uhrzeit? **Jetzt laden** drücken. Manche Kalender geben Änderungen verspätet weiter. |
| **Browser öffnet die Seite nicht** | Weboberfläche an? Gleiches Netz? Programm in der Firewall erlaubt? Port vielleicht schon belegt? |
| **API: 403** | Der Schlüssel ist falsch oder wurde erneuert. |
| **Passwort nicht lesbar** | Die Daten kommen von einem anderen PC. Passwort neu eingeben. |
| **Nichts davon hilft** | Debug auf `-vv` stellen, Fehler wiederholen und das Protokoll ansehen. |
