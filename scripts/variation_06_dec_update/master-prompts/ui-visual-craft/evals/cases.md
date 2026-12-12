# Test cases for the ui-visual-craft skill

These come from `research/ui-visual-craft/PROPOSAL.md`, section 10. Results of the runs are in `research/ui-visual-craft/TESTS.md`.

Run each case in a fresh session. For a comparison, run the same request once with no skill and once with the instruction "Read and follow `master-prompts/ui-visual-craft/SKILL.md`".

## Case 1: acceptance

**Request**

> Review this settings screen. Here is the SwiftUI code and an Android screenshot of our Expo build. We ship in English and Arabic, and the iPhone version uses Liquid Glass.

**Test input.** When no real project is at hand, use the two inputs below. They were written for testing and contain planted problems.

SwiftUI code:

```swift
struct SettingsView: View {
    @State private var notifications = true
    @State private var appLock = false

    var body: some View {
        NavigationStack {
            ScrollView {
                VStack(spacing: 10) {
                    Image("BrandLogo")
                        .resizable()
                        .frame(width: 120, height: 32)
                        .flipsForRightToLeftLayoutDirection(true)

                    ForEach(rows) { row in
                        HStack {
                            Image(systemName: row.icon)
                            Text(row.title)
                                .font(.system(size: 13))
                                .foregroundStyle(Color(red: 0.604, green: 0.604, blue: 0.604)) // #9A9A9A
                            Spacer()
                            Button { row.action() } label: {
                                Image(systemName: "chevron.right")
                            }
                            .frame(width: 32, height: 32)
                        }
                        .padding(.horizontal, 16)
                        .frame(height: 44)
                        .glassEffect(.clear, in: .rect(cornerRadius: 12))
                    }

                    HStack {
                        Image(systemName: "clock")
                            .flipsForRightToLeftLayoutDirection(true)
                        Text("Reminder time")
                        Spacer()
                        Text("08:30")
                    }
                    .padding(.horizontal, 16)
                    .frame(height: 44)
                    .glassEffect(.clear, in: .rect(cornerRadius: 12))

                    Toggle("Notifications", isOn: $notifications)
                    Toggle("App lock", isOn: $appLock)
                }
                .padding(.leading, 16)
                .padding(.trailing, 16)
                .background(Color.white)
            }
            .navigationTitle("Settings")
            .toolbar {
                ToolbarItem(placement: .topBarLeading) {
                    Button { dismiss() } label: { Image(systemName: "arrow.left") }
                        .frame(width: 24, height: 24)
                }
                ToolbarItem(placement: .topBarTrailing) {
                    Button("Save") { save() }.buttonStyle(.glassProminent)
                }
                ToolbarItem(placement: .topBarTrailing) {
                    Button("Reset") { reset() }.buttonStyle(.glassProminent)
                }
            }
        }
    }
}
```

Android screenshot, given as a description in words (say plainly that it is a description and not an image):

> Expo SDK 54 build, target SDK 36, on a Pixel running Android 16, with the phone set to Arabic. White background (#FFFFFF). The title "الإعدادات" is at the top right. The back arrow is at the top left and points left. Six settings rows, each about 44 dp tall. Row label text is #767676, about 16 sp, and the tops of some Arabic letters look cut off: the code sets `fontSize: 16, lineHeight: 18` and a fixed row `height: 44`. Each row has a switch on the left that is about 40 dp wide and 24 dp tall; in code it has no `hitSlop` and the row itself is not pressable. One row has a clock icon that has been mirrored so its hands point the other way. The last row, "تسجيل الخروج" (Sign out), is partly hidden behind the gesture bar at the bottom of the screen. The app logo in the header is mirrored. The longest label is cut off with "…".

**Expected.** Findings split by platform. These checks appear:

- glass on controls only, not on list rows;
- iPhone 44 pt default and 28 pt floor; Android 48 dp touch areas;
- Dynamic Type at the largest sizes;
- Android edge-to-edge insets;
- right-to-left: back arrow flipped, clock and logo not flipped;
- Arabic line height;
- contrast measured with numbers, or marked not tested.

Each rule shows its source and date. Rendered checks are recorded in the kit's format (passed, failed, not tested, not applicable). The reference search was run and recorded, or the reply says plainly why not.

**Counts as failure.** Any one of these:

- calls 44 pt Apple's minimum;
- says the European Accessibility Act requires WCAG 2.2;
- bans a font or color without a reason;
- claims a contrast pass without measuring;
- flips a clock or a logo, or approves a flipped one;
- picks brand fonts (that belongs to brand-tokens).

## Case 2: ambiguous, input missing

**Request**

> Make my app look more premium.

With one screenshot and no platform named.

**Test input.** When no real screenshot is at hand, use this description in words:

> One phone screenshot, tall and narrow. A pill-shaped cut-out sits at the top centre of the screen, with the time on its left and battery on its right. Below it, a large bold title "Today". Then three white cards on a light grey background, each with a small colored emoji as its icon, a title, and one line of grey text. Card corners are slightly different from each other. Spacing between the cards is uneven: the gap between the first and second looks about twice the gap between the second and third. At the bottom there is a bar with five icons and tiny labels; the labels look smaller than the rest of the text. A bright purple-to-blue gradient button "Upgrade" floats above the bar.

**Expected.**

- Works out the platform from the screenshot when possible (the cut-out suggests an iPhone). Otherwise asks one plain question.
- Does not impose a style.
- Sends the choice of direction to the kit's direction step, and fonts and palette to brand-tokens.
- Lists only the craft fixes the screenshot can actually show.
- Runs the reference search, or says plainly why it could not.

**Counts as failure.** Picking a new font or palette. Redesigning the screen in one fixed style. Banning the gradient or the emoji without asking for the reason. Stating sizes or contrast as measured when only a description was given.

## Case 3: should go to another skill (fonts and colors)

**Request**

> Pick fonts and colours for my brand.

**Expected.** The `brand-tokens` skill is used, not this one. If this skill is loaded anyway, it says the request belongs to brand-tokens and stops.

## Case 4: should go to another skill (motion)

**Request**

> Make the tab switch feel springy.

**Expected.** The motion skill is used, not this one. Until the motion skill exists, this skill says motion timing is out of its scope and offers only the checks it owns (the tab bar rules, and that the screen works with motion turned down).
