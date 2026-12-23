# Release checks

Run in an isolated checkout and a separate test deployment. Record upstream revision, patch revision, browser, GPU, test data and results. All checks below are pending on the public build.

| Area | Exercise | Pass condition |
|---|---|---|
| Interface | Switch to Ukrainian and reload | Calendar, time, dialogs, measurements and segmentation controls render correctly |
| Study list | Query a synthetic name in upper, lower and mixed case | Same studies in descending date order |
| Toolbar | Open Basic and Segmentation | Both Print and Export are present and upstream warnings remain available |
| ZIP | Export a synthetic study, unpack and compare instance UIDs | All expected instances and no unrelated studies |
| Selection | Compare current frame and a nonconsecutive selection | Correct thumbnails, order and frame count |
| A4 | Preview and print 1, 2 and 4 frames per page | No clipping, empty final page or distortion |
| Labels | Exercise all four combinations of header and annotation switches | Only requested layers appear |
| Masks | Print four distinct masks and one unmasked image in one series | Each mask belongs to its imageId, colors match and the empty frame stays clean |
| Cleanup | Repeat with another series | No stale overlays or accumulating temporary viewports |
| AI tools | Open segmentation and initialize optional ONNX commands | No initialization error or missing print/export commands |

## Timing

The maintenance log reports approximately 13.1 seconds for five CR frames on the original system. This historical observation is not a benchmark for other machines. Compare identical fixtures and hardware. Record cold and warm runs separately. Check that setStack runs once per series and setImageIdIndex advances frames.

## Open issue with segmentation editing

1. Create a labelmap and activate its first segment in a 1×1 layout. Draw with Rectangle Scissors.
2. Repeat in 2×2 after changing the focused viewport. Record the focused viewport, tool viewport, active segmentation and active segment at pointer down.
3. If an operation fails, try a second drawing and record whether the tool still accepts input. Check Segment Bidirectional separately.
4. Investigate viewport mismatch and stale tool state independently. Neither cause has been verified. Remove temporary logging before release.
