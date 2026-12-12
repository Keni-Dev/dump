---
name: research-deep
description: Investigate the items in an approved research outline, save a source-backed JSON record per item, and validate coverage. Use to run or resume a deep pass with existing outline.yaml and fields.yaml.
---

1. Open the named outline and its sibling `fields.yaml`. If no path was supplied, use the outline for the current topic. If several could match, ask which topic the user means. Resolve the output folder relative to the outline.
2. Use a distinct filename for each item, such as `Offer_timing.json`. Identify and resolve naming collisions before assigning work. Skip an existing record only after checking that it is valid, matches the current question and fields, and contains the required evidence. Repair a partial record or start a separate run if the scope has changed.
3. Follow the approved batch size and items per researcher. Give each available web researcher the full item, field definitions and its own output path. In a session without separate agents, complete the same items sequentially. Check before starting the next batch unless the user has already approved it.
4. For each item, find and open the original evidence. Include relevant competing findings and scope limits. Write English JSON using the exact field names as top-level keys. Mark an uncertain value with `[uncertain]` and list the affected field in the final `uncertain` array. Carry an unavailable source forward as a gap.
5. Validate each result with the sibling `research/validate_json.py` in this library. Example from the copied project root, with the topic and filename replaced by the real paths:

   ```sh
   python3 .agents/skills/research/validate_json.py -f .agents/research/TOPIC/fields.yaml -j .agents/research/TOPIC/results/ITEM.json
   ```

   When running in the source collection, omit the `.agents/` prefix. The script requires Python 3 and PyYAML. If it cannot run, check coverage against the field definitions directly and label that check manual. Also open the result, inspect the source links and decide whether the evidence supports its claims. Field coverage alone cannot establish that.
6. Report how many items finished, which failed or remain uncertain, and where the records are. Hand the results back to the prompt author with the specific decisions the evidence can support.
