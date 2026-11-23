# apple-ref: Apple Photos (iOS 27) reference pack

Raw material for the Saved Index redesign. Everything here comes from Apple's own sources (WWDC design talks, the iPhone User Guide for iOS 27, and the Human Interface Guidelines), collected on 23 Nov 2026. Each file was checked by eye to make sure it shows what its name says.

**For reference only.** These are Apple's images and text. Use them to measure and compare. Never ship them in the board, and never copy Apple's icons (SF Symbols) or font files into it.

## 1. `user-guide/screens/`: official iOS 27 Photos screens (light mode)

From the iPhone User Guide, iOS 27 edition (support.apple.com/guide/iphone). 490×1008 px renders of an iPhone screen.

| File | What it shows |
|---|---|
| 01-library-grid-years-months-all | Library grid. Bottom bar: Library button, Years / Months / All segmented control, Search button. Top: large title "Library", date, Sort & Filter button, Select. |
| 02-library-tab-selected | Library grid with "1,964 Items" subtitle. Bottom: Library / Collections tab bar plus a separate Search button. |
| 03-collections-tab | Collections tab: Memories, Pinned (Favorites, Recently Saved, Map), Albums, People & Pets, as horizontally scrolling rows with headings. |
| 04-albums-collection | Albums grid with Personal / Shared / Activity segmented control. |
| 05-day-collection | A single day: full-bleed hero photo with title and date, then a mixed grid. |
| 06-memories-collection | Memories: large rounded cards. |
| 07-viewer-photo-with-thumbnail-strip | One-up viewer: date and time title, thumbnail strip under the photo, bottom toolbar (Share · Favourite · Info · Adjust · Delete). |
| 08-viewer-info-panel | Info panel swiped up over the photo: Look Up, Ask Siri, Image Search, caption field, date, device, camera details. |
| 09-viewer-video | Video in the viewer: glass playback bar plus thumbnail strip. |
| 10-search-suggestions | Search: Photos / Collections segmented control, Top Results grid, suggestion list on glass, search field at the bottom above the keyboard. |
| 11-map-view | Map with photo pins and counts. |
| 12-share-sheet | Share sheet. |
| 13-edit-screen | Edit screen (not needed for the board, kept for completeness). |

`user-guide/glyphs/`: Apple's glyph images for each button the guide names (tab-library, tab-collections, search, sort-and-filter, info, more, layout-and-reorder, share, close, back, grid sizes). Use them only to match the size and weight of open-licence icons.

## 2. `stills/`: frames from Apple's design talks (1920×1080)

| File | Source | What it shows |
|---|---|---|
| generic-library-search-demo_NOT-photos(_b) | WWDC26 "Design intuitive search experiences" @02:21, @02:27 | **Not the Photos app.** A generic "Library" demo showing where a search field sits under a large title (back button, 4 columns). Use it only for search-field placement. For the real Photos grid, use user-guide/screens/01 and 02 (3 columns). |
| photos-search-tokens-bottom-bar | same talk @14:20 | Search tokens "Joshua Tree" + "2021" in a bottom glass bar over a 3-column grid. **This is the model for combined filters.** |
| photos-viewer-toolbar-groups / -zoom | WWDC25 "Get to know the new design system" @06:39, @06:34 | Viewer toolbar as glass groups: Share, then Favourite · Adjust · Info, then Delete. |
| search-tab-browse | WWDC26 search talk @00:25 | Search tab as a browse page. |
| search-tab-categories-iphone | WWDC26 search talk @11:04 | Search tab with category tiles. |
| tab-bar-with-search-tab, tab-bar-with-search | WWDC25 design-system talk @10:25, @10:43 | Tab bars with the separate round Search tab. |
| bottom-toolbar-product-page | WWDC25 "Meet Liquid Glass" @04:44 | Bottom toolbar on a content page. |
| action-sheet_OLD-style-before / _NEW-springs-from-button | design-system talk @06:56, @07:03 | Old bottom action sheet vs the new one that springs from the button that opened it. |
| sheet-new-recipe | design-system talk @07:00 | Sheet with close button and title. |
| scroll-edge-effect-over-text / -over-photo | "Meet Liquid Glass" @09:08, @09:19 | Scroll edge effect: content blurs and fades under the top controls instead of a divider line. |
| glass-material-over-photo, glass-toolbar-over-sand | "Meet Liquid Glass" @02:43, @02:48 | Glass controls over images. |

## 3. `clips/`: motion references (30 fps, so timings are good to about ±33 ms)

| File | What to study |
|---|---|
| glass-bar-morph | How a glass bar appears and changes shape. |
| glass-press-flex | How glass reacts to a press (flex and light). |
| action-sheet-springs-from-button | Menus and sheets growing from their source button. |
| sheet-drag-glass-recedes | Sheet dragged up: glass becomes more opaque and grows. |
| search-button-to-field | Search button expanding into a search field. |
| photos-search-tokens | Photos search tokens in the bottom bar. |
| photos-viewer-toolbar | The viewer's glass toolbar groups. |
| scroll-edge-effect | Scroll edge effect on text and on a photo. |
| tab-bars-with-search-tab | Several tab bars with the separate Search tab. |

Step through any clip frame by frame with `ffmpeg -i clip.mp4 -vf fps=30 frames/%03d.png` to time an animation.

## 4. `hig/`: Apple's Human Interface Guidelines as text

Materials, color, typography, layout, motion, accessibility, tab bars, toolbars, sidebars, sheets, search fields, scroll views, collections, buttons, design principles. Converted from Apple's own page data.

- `hig/system-colors.md`: **exact iOS 27 system colour values**: 12 colours plus 6 greys, each in light, dark, high-contrast light and high-contrast dark.
- `hig/typography.md` → "iOS, iPadOS Dynamic Type sizes": every text style at every size. The default size is the table with Large Title 34/41 and Body 17/22.

## 5. `transcripts/`: full timestamped transcripts of the five talks

2025-219 Meet Liquid Glass · 2025-356 Get to know the new design system · 2026-250 Principles of great design · 2026-292 Design intuitive search experiences · 2026-314 Learn CSS Grid Lanes (the new Safari layout for dense, uneven image grids; relevant to Field).

## What Apple's public material does NOT show, and how to fill the gap

| Missing | How to fill it |
|---|---|
| Photos in **dark mode** | Build dark from `hig/system-colors.md` (dark columns). Optional: 3 dark screenshots from your own iPhone (Library, viewer, Collections). |
| **Pinch-zoom** of the grid, **swipe between photos**, **swipe down to close**, opening the info panel **as motion** | Apple shows these only as still states (screens 01, 07, 08). Use Apple's motion rules from `hig/motion.md` and the clips above. Optional: one 30-second screen recording from your iPhone doing exactly these four gestures gives exact timings. |
| The **Sort & Filter menu** opened | Described in the guide (Added / Captured, filters, View Options, Show Map) but not pictured. Use `action-sheet_NEW-springs-from-button` for how it should look and move. |
