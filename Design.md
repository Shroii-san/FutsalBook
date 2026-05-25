================================================================================
DESIGN SYSTEM & UI SPECIFICATION
FutsalBook Android - Kivy Implementation
================================================================================

Dokumen ini mendokumentasikan design system untuk implementasi FutsalBook
menggunakan Python Kivy Framework. Desain merujuk pada mockup HTML yang
sudah dibuat sebagai reference visual.

Status: Design Reference
Platform: Android (Kivy)
Date: 24 April 2026

================================================================================

1. # DESIGN PHILOSOPHY

Prinsip Desain:
✓ Dark mode first (energy efficient, eye-friendly)
✓ Mobile-optimized (touch-friendly, responsive)
✓ Minimalist aesthetic (clean, focused)
✓ Clear information hierarchy
✓ Fast & snappy interactions
✓ Accessible color contrast (WCAG AA)
✓ Consistent component library

Target Users:

- Millennials & Gen Z futsal enthusiasts
- Quick & easy booking experience
- Modern, sleek interface
- Indonesian language first

================================================================================ 2. COLOR PALETTE
================================================================================

2.1 PRIMARY COLORS

Brand Green:

- Color Name: Spotify Green
- Hex: #1DB954
- RGB: 29, 185, 84
- Usage: Primary buttons, active states, success indicators, brand accent
- Semantic: Action, confirmation, go/proceed

Dark Navy (Background):

- Hex: #0D1B2A
- RGB: 13, 27, 42
- Usage: Main background, safe area
- Semantic: Primary container

  2.2 SECONDARY COLORS

Card Background:

- Hex: #102030
- RGB: 16, 32, 48
- Usage: Card, panel, dropdown backgrounds
- Semantic: Secondary container (slightly lighter than main bg)

Navigation Background:

- Hex: #0A1828
- RGB: 10, 24, 40
- Usage: Bottom navigation bar, footers
- Semantic: Darkest container

Input Background:

- Hex: #152535
- RGB: 21, 37, 53
- Usage: Input fields, text areas
- Semantic: Input container

  2.3 BORDER & DIVIDER COLORS

Primary Border:

- Hex: #1A3248
- RGB: 26, 50, 72
- Usage: Card borders, dividers, separators

Secondary Border:

- Hex: #1E3548
- RGB: 30, 53, 72
- Usage: Input field borders, lighter dividers

Tertiary Border:

- Hex: [Lighter variant]
- Usage: Very subtle separations

  2.4 TEXT COLORS

Primary Text:

- Hex: #EEF2F5
- RGB: 238, 242, 245
- Usage: Main headings, primary content text
- Size: 14-24sp for headings
- Weight: 600-700 (bold)

Secondary Text:

- Hex: #6C8EA4
- RGB: 108, 142, 164
- Usage: Subheadings, descriptions, labels
- Size: 12-14sp
- Weight: 400-500 (regular)

Tertiary Text:

- Hex: #4A6A82
- RGB: 74, 106, 130
- Usage: Captions, disabled states, very light content
- Size: 10-12sp
- Weight: 400 (regular)

  2.5 SEMANTIC COLORS (Status Indicators)

Success / Confirmed:

- Hex: #1DB954
- RGB: 29, 185, 84
- Background: #082B15 (darker green)
- Usage: Confirmed bookings, success messages, active indicators

Warning / Pending:

- Hex: #F4C430
- RGB: 244, 196, 48
- Background: #2B2100 (darker yellow/gold)
- Usage: Pending bookings, awaiting action, warnings

Error / Cancelled:

- Hex: #E74C3C
- RGB: 231, 76, 60
- Background: #2B0A0A (dark red)
- Usage: Cancelled bookings, errors, rejection, destructive actions

Info / Neutral:

- Hex: #6C8EA4 (gray-blue)
- Usage: Informational messages, secondary information

  2.6 COLOR ACCESSIBILITY

Contrast Ratios (WCAG AA standard):

- Primary text (#EEF2F5) on background (#0D1B2A): 16:1 ✓ (AAA)
- Secondary text (#6C8EA4) on background (#0D1B2A): 7.2:1 ✓ (AA)
- Button text (#071A0E) on button bg (#1DB954): 14:1 ✓ (AAA)

Dark Mode Considerations:

- All text is light to dark background (no light bg text)
- No pure white (#FFFFFF) to reduce eye strain
- Warm light colors preferred over cool whites

================================================================================ 3. TYPOGRAPHY SYSTEM
================================================================================

3.1 FONT FAMILY

Primary Font Family:

- Name: Roboto (Google Fonts)
- Source: Bundled with Kivy
- Format: .ttf file
- Fallback: Kivy default sans-serif

Font Weights Available:

- 400: Regular (body text, standard)
- 500: Medium (labels, secondary headings)
- 600: Semi-bold (emphasis, section headers)
- 700: Bold (main headings, important text)
- 900: Black (extreme emphasis, rarely used)

  3.2 TYPOGRAPHY SCALE

Heading 1 (H1 / Major Headlines):

- Size: 24sp (scale points)
- Weight: 700 (bold)
- Line height: 1.2
- Color: #EEF2F5
- Usage: Screen titles, major section headers
- Example: "FutsalBook", "Booking Lapangan"

Heading 2 (H2 / Section Headers):

- Size: 18sp
- Weight: 700 (bold)
- Line height: 1.3
- Color: #EEF2F5
- Usage: Main content sections, page headers
- Example: "📋 Riwayat Booking", "🔧 Admin Panel"

Heading 3 (H3 / Subsection Headers):

- Size: 14sp
- Weight: 600 (semi-bold)
- Line height: 1.4
- Color: #EEF2F5
- Usage: Subsection titles, card headings
- Example: "Pilih Lapangan", "Status Booking"

Body Text (Normal):

- Size: 14sp
- Weight: 400 (regular)
- Line height: 1.5
- Color: #EEF2F5
- Usage: Main content, descriptions, paragraphs
- Example: Booking details, explanations

Body Text (Small):

- Size: 12sp
- Weight: 400 (regular)
- Line height: 1.4
- Color: #6C8EA4
- Usage: Secondary information, subtext, labels
- Example: "Menunggu verifikasi admin"

Caption / Small Text:

- Size: 10sp
- Weight: 400 (regular)
- Line height: 1.3
- Color: #4A6A82
- Usage: Tiny labels, captions, auxiliary information
- Example: Status bar, timestamp

Label (Form):

- Size: 10sp (sometimes 9sp)
- Weight: 500 (medium)
- Line height: 1.2
- Color: #6C8EA4
- Usage: Form field labels, input descriptions
- Example: "Username", "Pilih Tanggal"

Button Text:

- Size: 11sp-12sp
- Weight: 600 (semi-bold)
- Text transform: UPPERCASE
- Color: Depends on button type
- Usage: Call-to-action buttons
- Example: "MASUK", "BOOKING SEKARANG"

  3.3 TEXT STYLES (Kivy Implementation)

Define in Kivy .kv:

```
<size_h1@Label>:
    font_size: '24sp'
    font_name: 'assets/fonts/Roboto-Bold.ttf'
    color: (238/255, 242/255, 245/255, 1)

<size_h2@Label>:
    font_size: '18sp'
    font_name: 'assets/fonts/Roboto-Bold.ttf'
    color: (238/255, 242/255, 245/255, 1)

<size_body@Label>:
    font_size: '14sp'
    font_name: 'assets/fonts/Roboto-Regular.ttf'
    color: (238/255, 242/255, 245/255, 1)

<size_caption@Label>:
    font_size: '10sp'
    font_name: 'assets/fonts/Roboto-Regular.ttf'
    color: (74/255, 106/255, 130/255, 1)
```

================================================================================ 4. COMPONENT LIBRARY
================================================================================

4.1 BUTTONS

Primary Button (Green):
┌─────────────────────────────┐
│ BOOKING SEKARANG │
└─────────────────────────────┘

Specification:

- Background: #1DB954 (green)
- Text: #071A0E (dark text for contrast)
- Text style: UPPERCASE, 600 weight, 11-12sp
- Padding: 12px vertical, 16px horizontal
- Border radius: 8dp (medium rounded corners)
- Height: 44dp (touch-friendly)
- State:
  - Normal: #1DB954
  - Pressed: Slightly darker (#1A9D47)
  - Disabled: #1DB954 with 40% opacity
- Animation: 150ms transition on press

Kivy Implementation:

```python
MDRaisedButton:
    text: 'MASUK'
    size_hint_x: 1
    height: dp(44)
    md_bg_color: (29/255, 185/255, 84/255, 1)
    text_color: (7/255, 26/255, 14/255, 1)
    font_size: '11sp'
```

Secondary Button (Outline):
┌─────────────────────────────┐
│ ← KEMBALI │
└─────────────────────────────┘

Specification:

- Border: 1.5px solid #1DB954
- Text: #1DB954 (green)
- Background: Transparent
- Padding: 10px vertical, 12px horizontal
- Border radius: 8dp
- Height: 36dp
- Usage: Navigation, secondary actions

Tertiary Button (Destructive/Red):
┌─────────────────────────────┐
│ ✘ TOLAK │
└─────────────────────────────┘

Specification:

- Background: #2B0A0A (dark red)
- Text: #E74C3C (red)
- Border: 1px solid #4A1010
- Padding: 8px vertical, 12px horizontal
- Border radius: 6dp
- Height: 32dp
- Usage: Destructive actions (reject, cancel, delete)

Neutral Button (Dark/Gray):
┌─────────────────────────────┐
│ ← Back │
└─────────────────────────────┘

Specification:

- Background: #102030 (card bg)
- Text: #6C8EA4 (secondary text)
- Border: 1px solid #1A3248
- Padding: 8px vertical, 12px horizontal
- Border radius: 6dp
- Height: 32dp
- Usage: Secondary navigation, less prominent actions

  4.2 INPUT FIELDS

Text Input (Username, Password, etc):
┌─────────────────────────────┐
│ Username │
│ ┌───────────────────────┐ │
│ │ budi_santoso │ │
│ └───────────────────────┘ │
└─────────────────────────────┘

Specification:

- Background: #152535
- Text: #99B4C8 (muted)
- Border: 1px solid #1E3548
- Border radius: 7dp
- Padding: 8px horizontal, 6px vertical
- Font size: 9.5sp
- Height: 36dp
- Label:
  - Color: #6C8EA4
  - Size: 8.5sp
  - Margin bottom: 3dp

Focus State:

- Border color: #1DB954 (green)
- Glow: Subtle green shadow

Kivy Implementation:

```python
MDTextField:
    mode: 'rectangle'
    size_hint_x: 1
    height: dp(36)
    hint_text: 'Username'
    hint_text_color_focus: (29/255, 185/255, 84/255, 1)
    line_color_focus: (29/255, 185/255, 84/255, 1)
    text_color_focus: (238/255, 242/255, 245/255, 1)
```

Date/Time Picker:

- Native Android date/time picker
- Green accent color (#1DB954)
- 24-hour format for time (HH:MM)
- ISO date format (YYYY-MM-DD)

Dropdown / Spinner:
┌─────────────────────────────┐
│ Lapangan ▼ │
│ ┌─────────────────────────┐ │
│ │ Lapangan A │ │
│ │ Lapangan B ✓ │ │
│ │ Lapangan C │ │
│ └─────────────────────────┘ │
└─────────────────────────────┘

Specification:

- Background: #102030 (card bg)
- Border: 1px solid #1A3248
- Border radius: 6dp
- Padding: 10dp
- Text: #EEF2F5
- Dropdown arrow: #6C8EA4
- Selected item: #1DB954 checkmark
- Height: 40dp

  4.3 CARDS

Booking Card:
┌─────────────────────────────────────┐
│ 🏟️ Lapangan A STAT │
│ ─────────────────────────────────── │
│ 📅 15 Jun 2025 🕐 09:00 – 11:00 │
│ 💰 Rp 160.000 [Batalkan] │
└─────────────────────────────────────┘

Specification:

- Background: #102030
- Border: 1px solid #1A3248
- Border radius: 12dp
- Padding: 10dp (all sides)
- Shadow: Subtle (0 2px 4px rgba(0,0,0,0.3))
- Content spacing: 4dp between lines

Structure:

- Header: Venue name (bold) + status tag (right)
- Details: Date & time (secondary text)
- Footer: Price + action button

Info Card (Slot Availability):
┌─────────────────────────────────────┐
│ Slot yang tersedia hari ini: │
│ ● 08:00 – 10:00 │
│ ● 12:00 – 14:00 │
│ ● 18:00 – 20:00 │
└─────────────────────────────────────┘

Specification:

- Background: #1A2B10 (dark green tint)
- Border: 1px solid #1E3E14 (green border)
- Border radius: 7dp
- Padding: 9dp
- Text color: #1DB954 (green)
- Bullet points: Small green circles

Admin Stats Card:
┌──────────────┬──────────────┐
│ Pending │ Total Hari │
│ 3 │ 5 │
└──────────────┴──────────────┘

Specification:

- Background: #102030
- Border: 1px solid #1A3248
- Border radius: 8dp
- Padding: 7dp
- Layout: 2x2 grid
- Label: #6C8EA4 (8sp)
- Number: #EEF2F5 (16sp, bold)

  4.4 STATUS TAGS / BADGES

Pending Tag:
┌────────────┐
│ PENDING │
└────────────┘

Specification:

- Background: #2B2100
- Text: #F4C430 (yellow)
- Border radius: 5dp
- Padding: 2px vertical, 6px horizontal
- Font size: 8sp
- Font weight: 600

Confirmed Tag:
┌────────────┐
│ KONFIRMASI │
└────────────┘

Specification:

- Background: #082B15
- Text: #1DB954 (green)
- Border radius: 5dp
- Padding: 2px vertical, 6px horizontal
- Font size: 8sp
- Font weight: 600

Cancelled Tag:
┌────────────┐
│ BATAL │
└────────────┘

Specification:

- Background: #2B0A0A
- Text: #E74C3C (red)
- Border radius: 5dp
- Padding: 2px vertical, 6px horizontal
- Font size: 8sp
- Font weight: 600

  4.5 NAVIGATION

Bottom Navigation Bar:
┌─────────────────────────────────────┐
│ 🏠 ⚽ 📋 │
│ Beranda Booking Riwayat │
│ ● │
└─────────────────────────────────────┘

Specification:

- Background: #0A1828 (darkest)
- Border top: 1px solid #1A3248
- Height: 60-64dp (48dp content + padding)
- Layout: Horizontal flex, centered
- Item spacing: Equal flex distribution

Per Item:

- Icon: 16-18sp (emoji or icon)
- Label: 8.5sp, secondary text color (#4A6A82)
- Active indicator:
  - Dot: 16x3dp, green (#1DB954), bottom
  - Label color: #1DB954

Top Status Bar:
┌─────────────────────────────────────┐
│ 9:41 ●●● │
└─────────────────────────────────────┘

Specification:

- Background: #0A1828
- Height: 14dp
- Font size: 8sp
- Color: #4A6A82
- Padding: 0 10dp
- Layout: Flex space-between

Kivy Implementation:

```python
MDBottomNavigation:
    MDBottomNavigationItem:
        name: 'beranda'
        icon: 'home'
        text: 'Beranda'

    MDBottomNavigationItem:
        name: 'booking'
        icon: 'basketball'
        text: 'Booking'
```

4.6 DIVIDERS & SEPARATORS

Horizontal Divider:
─────────────────────────────

Specification:

- Height: 1px
- Color: #1A3248
- Margin: 12dp horizontal

Vertical Divider:
│

Specification:

- Width: 1px
- Height: [dynamic]
- Color: #1A3248

Usage:

- Separate sections within cards
- Divide header from content
- Split layout columns

  4.7 ICONS & MATERIAL DESIGN

Icon System:

- Primary: KivyMD Material Design Icons (professional, consistent)
- Secondary: Custom SVG icons (if needed)

Material Design Icons Mapping:

- ⚽ -> `soccer` (Brand / Ball)
- 🏠 -> `home` (Navigation / Home)
- 🏟️ -> `stadium` (Venue / Lapangan)
- 📋 -> `clipboard-text-clock-outline` (History / History)
- 📅 -> `calendar` (Date)
- 🕐 -> `clock-outline` (Time)
- 💰 -> `cash` (Money / Price)
- 👤 -> `account` (User / Profile)
- 🔧 -> `wrench` (Admin / Tools)
- ✔ -> `check` (Confirm)
- ✘ -> `close` (Reject / Cancel)
- `chevron-right` (Navigation / Arrow)

Icon Size:

- Large: 32sp (main headings, hero)
- Medium: 24sp (navigation, cards)
- Small: 16sp (inline labels)

Icon Color:

- Primary: #EEF2F5 (white)
- Secondary: #1DB954 (green, for active)
- Neutral: #6C8EA4 (gray, disabled)

================================================================================ 5. LAYOUT PATTERNS
================================================================================

5.1 SCREEN LAYOUT (STANDARD)

┌─────────────────────────────────┐
│ [Status Bar] 9:41 ●●● │ Height: 14dp
├─────────────────────────────────┤
│ │
│ │
│ [Content Area] │ Flex: 1
│ Safe area: 12dp padding │
│ │
│ │
├─────────────────────────────────┤
│ 🏠 ⚽ 📋 │ Height: 60dp
│ Beranda Booking Riwayat │ Bottom nav
└─────────────────────────────────┘

Safe Area:

- Top: 12dp (after status bar)
- Horizontal: 12dp padding
- Bottom: 8dp (before nav bar)

  5.2 CARD LAYOUT (BOOKING CARD)

┌───────────────────────────────┐
│ 🏟️ Lapangan A PENDING │ Header: flex, space-between
├───────────────────────────────┤
│ 📅 15 Jun 2025 🕐 09:00-11:00 │ Details: secondary text
│ │
│ 💰 Rp 160.000 [Batalkan] │ Footer: flex, space-between
└───────────────────────────────┘

Internal Spacing:

- Top padding: 10dp
- Left/right padding: 10dp
- Bottom padding: 10dp
- Line spacing: 4dp
- Action button width: 80-100dp

  5.3 FORM LAYOUT

┌──────────────────────────────┐
│ [Title] │ H2: 18sp, margin-bottom 16dp
│ │
│ Username │ Label: 8.5sp, margin-bottom 3dp
│ ┌────────────────────────┐ │ Input: height 36dp
│ │ Input field │ │
│ └────────────────────────┘ │
│ │ Margin-bottom: 12dp
│ Password │
│ ┌────────────────────────┐ │
│ │ •••••••••• │ │
│ └────────────────────────┘ │
│ │ Margin-bottom: 12dp
│ ┌────────────────────────┐ │
│ │ MASUK │ │ Button: full width, height 44dp
│ └────────────────────────┘ │
│ │ Margin-bottom: 10dp
│ Belum punya akun? │ Link: 8.5sp, secondary text
│ Daftar di sini │ Link color: #1DB954
└──────────────────────────────┘

Field Spacing:

- Between fields: 12dp
- Field to button: 12dp
- Button to text: 10dp
- Max width: Full screen width - 24dp padding

  5.4 LIST LAYOUT (BOOKING HISTORY)

┌──────────────────────────────┐
│ ← Kembali │ Breadcrumb: 9sp, secondary
│ │ Margin-bottom: 8dp
│ 📋 Riwayat Booking │ H2: 14sp, bold
│ │ Margin-bottom: 12dp
├──────────────────────────────┤
│ ┌────────────────────────┐ │
│ │ 🏟️ Lapangan A KONFIR │ │ Card: height dynamic
│ │ 📅 15 Jun 🕐 09-11 │ │
│ │ 💰 Rp 160.000 │ │
│ └────────────────────────┘ │ Gap: 8dp between cards
│ │
│ ┌────────────────────────┐ │
│ │ 🏟️ Lapangan B PENDING│ │
│ │ 📅 20 Jun 🕐 14-16 │ │
│ │ 💰 Rp 160.000 [Batalkan] │
│ └────────────────────────┘ │
│ │
│ ┌────────────────────────┐ │
│ │ 🏟️ Lapangan C BATAL │ │
│ │ 📅 10 Jun 🕐 08-09 │ │
│ │ 💰 Rp 60.000 │ │
│ └────────────────────────┘ │
│ │
└──────────────────────────────┘

Scrolling Area:

- Content: scrollable if > 1 screen
- Padding: 12dp horizontal, 8dp top
- Scroll indicator: Subtle (#1A3248)
- Card spacing: 8dp

  5.5 GRID LAYOUT (ADMIN STATS)

┌────────────┬────────────┐
│ Pending │ Total Hari │
│ 3 │ 5 │
├────────────┼────────────┤
│ Dikonfir │ Total Book │
│ 2 │ 12 │
└────────────┴────────────┘

Specification:

- Grid: 2 columns
- Column gap: 6dp
- Row gap: 6dp
- Card height: 60dp
- Each cell: equally sized

  5.6 MODAL / DIALOG

┌─────────────────────────────────┐
│ [Header] │ Title: centered, 14sp bold
├─────────────────────────────────┤
│ │
│ [Content Area] │ Content: centered, scrollable
│ │ Padding: 16dp
│ │
├─────────────────────────────────┤
│ [Cancel] [Confirm] │ Buttons: flex, space-between
└─────────────────────────────────┘ Height: 40dp

Specification:

- Background: #102030 (card bg)
- Border radius: 12dp
- Width: 90% of screen max (max 400dp)
- Padding: 16dp
- Border: 1px solid #1A3248

Button Layout:

- Left: Cancel (outline style)
- Right: Confirm (green style)
- Height: 36dp
- Spacing: 8dp between

================================================================================ 6. SPACING & SIZING SYSTEM
================================================================================

6.1 SPACING SCALE (DP - Density Independent Pixels)

Base Unit: 4dp

Scale:

- 2dp = 0.5x (very tight)
- 4dp = 1x (base)
- 6dp = 1.5x (tight)
- 8dp = 2x (normal)
- 12dp = 3x (comfortable)
- 16dp = 4x (generous)
- 20dp = 5x (large)
- 24dp = 6x (extra large)
- 32dp = 8x (huge)

Usage Guidelines:

- Button padding: 8-12dp vertical, 12-16dp horizontal
- Card padding: 10-12dp
- Screen padding: 12-16dp
- Component spacing: 8-12dp
- Line spacing: 4-8dp

  6.2 SIZING SCALE (SP - Scaled Pixels for Text)

Font Sizes:

- 8sp = Extra small (captions, labels)
- 9sp = Small (secondary labels)
- 10sp = Small (input labels, small text)
- 11sp = Small-medium (button text, small body)
- 12sp = Medium (body text, secondary)
- 14sp = Body (main content)
- 16sp = Large (admin stats numbers)
- 18sp = Large (section headers)
- 24sp = Extra large (screen titles)

Touch Target Sizes:

- Minimum: 44dp (button, tap area)
- Preferred: 48dp
- Icon: 24-32dp diameter
- Checkbox/Radio: 20dp

Component Heights:

- Button (primary): 44dp
- Button (secondary): 36dp
- Button (tertiary): 32dp
- Input field: 36-40dp
- Card: 80-120dp (dynamic)
- Bottom nav: 60dp
- Status bar: 14dp

Component Widths:

- Full width: 100% - 24dp padding
- Half width: (100% - 30dp) / 2
- Third width: (100% - 36dp) / 3
- Button: Full width or 120dp (fixed)

  6.3 BORDER RADIUS SCALE

Subtle (Minimal Rounding):

- 4dp (slight rounding, technical feel)
- Usage: Inputs, small components

Medium Rounding:

- 6dp (balanced, modern)
- Usage: Buttons, tags, small cards

Comfortable:

- 8dp (friendly, standard)
- Usage: Buttons, modals

Large Rounding:

- 12dp (bold, welcoming)
- Usage: Cards, larger components

Extra Large (Phone Frame):

- 24dp (strong visual statement)
- Usage: Phone frame mockup only

  6.4 SHADOW SYSTEM

No Shadows (Clean Design):

- Primary approach for dark mode
- Uses borders instead (1px solid #1A3248)

Subtle Shadows (Optional):

- Elevation 1: 0 2px 4px rgba(0,0,0,0.3)
- Usage: Cards, modals
- Light and minimal

================================================================================ 7. INTERACTIVE STATES
================================================================================

7.1 BUTTON STATES

Default State:

- Color: #1DB954 (primary green)
- Opacity: 100%
- Transform: scale 1.0

Hover State (Desktop/Tablet):

- Color: Slightly darker (#1A9D47)
- Opacity: 100%
- Transform: scale 1.02

Pressed State:

- Color: #156C41 (much darker)
- Opacity: 100%
- Transform: scale 0.98
- Duration: 150ms animation

Disabled State:

- Color: #1DB954 (same)
- Opacity: 40%
- Cursor: not-allowed
- Text: no interaction feedback

Focus State (Accessibility):

- Outline: 2px solid #1DB954
- Outline offset: 2dp

  7.2 INPUT FIELD STATES

Default State:

- Background: #152535
- Border: 1px solid #1E3548
- Text color: #99B4C8 (muted)

Focused State:

- Background: #152535 (same)
- Border: 2px solid #1DB954 (green, thicker)
- Text color: #EEF2F5 (bright)
- Shadow: 0 0 8px rgba(29,185,84,0.2)

Error State:

- Background: #2B0A0A (dark red)
- Border: 2px solid #E74C3C (red)
- Text color: #EEF2F5
- Helper text: #E74C3C
- Shadow: 0 0 8px rgba(231,76,60,0.2)

Filled State:

- Background: #152535
- Border: 1px solid #1DB954 (green, subtle)
- Text color: #EEF2F5
- Checkmark: Optional, green

Disabled State:

- Background: #0D1B2A
- Border: 1px solid #1A3248
- Text color: #4A6A82
- Cursor: not-allowed
- Opacity: 60%

  7.3 CARD STATES

Default State:

- Background: #102030
- Border: 1px solid #1A3248
- Opacity: 100%
- Scale: 1.0

Hover State:

- Background: #102030 (same)
- Border: 1px solid #1DB954 (green highlight)
- Shadow: 0 2px 8px rgba(29,185,84,0.15)
- Scale: 1.02
- Duration: 150ms

Active/Selected State:

- Background: #102030
- Border: 2px solid #1DB954 (thicker green)
- Shadow: 0 2px 8px rgba(29,185,84,0.25)

Disabled State:

- Background: #0D1B2A
- Border: 1px solid #1A3248
- Opacity: 60%
- Pointer: none

  7.4 NAVIGATION STATES

Inactive Item:

- Icon color: #4A6A82
- Label color: #4A6A82
- Scale: 1.0

Active Item:

- Icon color: #EEF2F5
- Label color: #1DB954
- Indicator: 3dp bar at bottom, green
- Scale: 1.0

Pressed Item:

- Scale: 0.95
- Duration: 100ms

Animation:

- Transition between screens: Fade (200ms) or Slide (300ms)
- Tab change: Smooth transition

================================================================================ 8. ANIMATIONS & TRANSITIONS
================================================================================

8.1 TIMING

Standard Animation Durations:

- Quick feedback: 100ms (button press)
- Normal transition: 200ms (fade, scale)
- Smooth transition: 300ms (slide, complex)
- Delayed: 500-1000ms (entrance animation)

Easing Functions:

- Ease-in-out (standard): Smooth, natural feel
- Ease-out (quick reactions): Fast start, slow end
- Linear (specific): Constant speed

  8.2 ANIMATIONS

Button Press Animation:

- Scale: 1.0 → 0.98 (pressed) → 1.0 (release)
- Duration: 150ms
- Easing: ease-out

Card Hover Animation:

- Shadow: Subtle increase
- Border color: Gray → Green
- Scale: 1.0 → 1.02
- Duration: 200ms
- Easing: ease-out

Page Transition:

- Fade: Opacity 0 → 1 (200ms)
- Or Slide: Translate X: -100% → 0 (300ms)
- Easing: ease-in-out

Entrance Animation (First Screen):

- Logo bounce: Scale 0.8 → 1.0 (500ms)
- Fade in: Opacity 0 → 1 (400ms)
- Delay: Stagger elements (50ms apart)

Loading State:

- Spinner: Rotate 360° continuous (1000ms per rotation)
- Color: #1DB954 (green)
- Size: 24dp

  8.3 TRANSITIONS

Screen Navigation:

- Method: Fade transition (clean, modern)
- Duration: 200ms
- Color: #0D1B2A (fade to background)

Bottom Navigation:

- Method: Instant tab switch + content fade
- Duration: 150ms
- Content indicator: Dot position moves instantly

Modal Opening:

- Method: Scale + fade
- Scale: 0.8 → 1.0
- Opacity: 0 → 1
- Duration: 250ms
- Easing: ease-out

Notification/Toast:

- Entrance: Slide up from bottom (200ms)
- Exit: Slide down (200ms)
- Display duration: 3-4 seconds

================================================================================ 9. DARK MODE & THEMING
================================================================================

9.1 COLOR THEME

Primary Palette:

- Background: #0D1B2A (navy)
- Surface: #102030 (lighter navy)
- Accent: #1DB954 (green)
- Text: #EEF2F5 (light)
- Secondary: #6C8EA4 (gray-blue)

Theme Configuration (Kivy):

```python
theme_colors = {
    'primary': (29/255, 185/255, 84/255),      # Green
    'background': (13/255, 27/255, 42/255),    # Dark navy
    'surface': (16/255, 32/255, 48/255),       # Card bg
    'error': (231/255, 76/255, 60/255),        # Red
    'warning': (244/255, 196/255, 48/255),     # Yellow
    'text_primary': (238/255, 242/255, 245/255),
    'text_secondary': (108/255, 142/255, 164/255),
}
```

9.2 SYSTEM THEME INTEGRATION

Android Dark Mode:

- App respects system dark mode setting
- Default: Always dark (no light mode in v1)
- No light theme variant (future consideration)

Status Bar Style:

- Status bar background: Match app background (#0D1B2A)
- Status bar text: Light (white icons)
- Navigation bar: Same dark background

  9.3 CONTRAST & ACCESSIBILITY

WCAG AA Compliance:

- Primary text on background: 16:1 ratio ✓
- Secondary text on background: 7.2:1 ratio ✓
- Button text on button: 14:1 ratio ✓
- All combinations meet AA standard

Color-blind Friendly:

- Not relying on color alone for information
- Status indicated by text + color
- Icons used for additional clarity

================================================================================ 10. RESPONSIVE DESIGN
================================================================================

10.1 SCREEN SIZE BREAKPOINTS

Small Phone (< 5"):

- Width: 360dp
- Padding: 12dp
- Font size: Slightly reduced (9sp minimum)
- Component height: 40dp buttons (slightly smaller)
- Layout: Single column, vertical stacking

Standard Phone (5-6"):

- Width: 390-420dp (primary target)
- Padding: 12-16dp
- Font size: Normal
- Component height: 44dp buttons
- Layout: Single column, optimal

Large Phone (6+"):

- Width: 430dp+
- Padding: 16dp
- Font size: Normal
- Component height: 48dp buttons
- Layout: Can use 2-column for admin panel

Tablet (7+"):

- Width: 600dp+
- Padding: 20dp
- Font size: Normal
- Component height: 48dp buttons
- Layout: Multi-column, card grid possible

  10.2 RESPONSIVE UTILITIES

Safe Area Handling:

- Top safe area: 12dp (status bar)
- Bottom safe area: 8dp (nav bar)
- Left/right: 12dp padding
- Account for notch/rounded corners

Flexible Layouts:

- Use flex:1 in Kivy for flexible sizing
- Relative sizing for responsive width
- Grid for multi-column layouts
- Avoid fixed width except buttons

Maximum Content Width:

- Prefer 100% width - 24dp padding
- Max width for large screens: 400dp (cards)
- Two-column grids: Each 50% - gap

================================================================================ 11. ASSET REQUIREMENTS
================================================================================

11.1 FONT FILES

Roboto Font Family:

- Roboto-Regular.ttf (400 weight)
- Roboto-Medium.ttf (500 weight)
- Roboto-Bold.ttf (700 weight)

Location: /assets/fonts/

Source: Download from Google Fonts

- https://fonts.google.com/specimen/Roboto

  11.2 ICON ASSETS

Emoji/Unicode Icons:

- No image files needed (use Unicode)
- System emoji font rendering
- Fallback: Roboto Emoji

Optional: Material Design Icons (via Kivy):

- home, basketball, clipboard, calendar, clock, user, settings, etc.
- Source: Kivy Garden or Material Icons

  11.3 IMAGE ASSETS

App Logo:

- Size: 192x192px (app icon)
- Format: PNG with transparency
- Color: Green (#1DB954) or white
- Style: Simple, recognizable
- Variants:
  - Full color (primary)
  - Monochrome (white for notification)

Splash Screen (Optional):

- Size: 1080x1920px (full screen)
- Format: PNG or WebP
- Content: Logo centered, brand text
- Background: Dark navy (#0D1B2A)

  11.4 COLOR PALETTE FILE

Export for Developers:

```
PRIMARY_GREEN = #1DB954
BACKGROUND_DARK = #0D1B2A
BACKGROUND_CARD = #102030
BACKGROUND_NAV = #0A1828
TEXT_PRIMARY = #EEF2F5
TEXT_SECONDARY = #6C8EA4
TEXT_TERTIARY = #4A6A82
BORDER_PRIMARY = #1A3248
BORDER_SECONDARY = #1E3548
STATUS_SUCCESS = #1DB954 (bg: #082B15)
STATUS_WARNING = #F4C430 (bg: #2B2100)
STATUS_ERROR = #E74C3C (bg: #2B0A0A)
```

================================================================================ 12. IMPLEMENTATION NOTES FOR KIVY
================================================================================

12.1 KIVY-SPECIFIC CONSIDERATIONS

Colors in Kivy (0-1 scale):

- Use tuple format: (R/255, G/255, B/255, Alpha/255)
- Example: #1DB954 = (29/255, 185/255, 84/255, 1)
- Alpha: 1.0 = opaque, 0.5 = 50% transparent

Font Sizing:

- Use 'sp' unit for text (scale-independent)
- Not 'px' (pixel-dependent, inconsistent)
- Set via font_size: '14sp' property

Layout System:

- Use RelativeLayout for positioning
- Use BoxLayout (vertical/horizontal) for flow
- Use GridLayout for 2+ column layouts
- Avoid absolute positioning

Color Variables (Best Practice):

```python
# In main app file
from kivy.core.window import Window

app_colors = {
    'primary_green': [29/255, 185/255, 84/255, 1],
    'bg_dark': [13/255, 27/255, 42/255, 1],
    'bg_card': [16/255, 32/255, 48/255, 1],
    'text_primary': [238/255, 242/255, 245/255, 1],
    'text_secondary': [108/255, 142/255, 164/255, 1],
}
```

12.2 KV FILE STRUCTURE

Use .kv files for UI layout (separation of concerns):

- main.kv (navigation, screens)
- screens/login.kv (login screen)
- screens/booking.kv (booking screen)
- components/buttons.kv (reusable components)
- components/cards.kv (card components)

Define custom widgets:

```python
<GreenButton@MDRaisedButton>:
    md_bg_color: app.theme_colors['primary_green']
    text_color: [7/255, 26/255, 14/255, 1]
    font_size: '11sp'

<BookingCard@MDCard>:
    size_hint_y: None
    height: dp(80)
    md_bg_color: app.theme_colors['bg_card']
```

12.3 TESTING RESPONSIVE DESIGN

Kivy Window Testing:

```python
from kivy.core.window import Window

# Test different sizes
Window.size = (360, 800)   # Small phone
Window.size = (420, 900)   # Standard phone
Window.size = (600, 1024)  # Tablet
```

12.4 PERFORMANCE OPTIMIZATION

- Cache layouts to avoid rebuilding
- Use canvas instructions for complex graphics
- Minimize on_touch methods
- Lazy load list items (RecycleView)
- Profile memory usage (Android Profiler)

================================================================================ 13. DESIGN SYSTEM VERSIONING
================================================================================

Version History:

- v1.0 (24 April 2026): Initial design system based on mockup
- Future versions: Updates as design evolves

Change Log:

- [Placeholder for future changes]

Updates & Maintenance:

- Review after first testing phase
- Document changes in CHANGELOG.md
- Communicate updates to development team

================================================================================ 14. DESIGN RESOURCES
================================================================================

Reference Files:

- futsalbook_mockup.html (original mockup)
- design.md (this file)

Color Picker Tools:

- Color converter: https://htmlcolorcodes.com/
- Contrast checker: https://webaim.org/resources/contrastchecker/
- Palette generator: https://coolors.co/

Kivy Documentation:

- Main: https://kivy.org/doc/stable/
- Widgets: https://kivy.org/doc/stable/api-kivy.uix.html
- Colors: https://kivy.org/doc/stable/api-kivy.core.html

Material Design Reference:

- Google Material Design: https://material.io/design/
- Material Components: https://m3.material.io/
- Dark Mode Guidelines: https://material.io/design/color/dark-theme.html

================================================================================
END OF DESIGN SYSTEM DOCUMENTATION
================================================================================
