"""Question bank: Together AI practice problems.

Same entry format as bank_a (see P there). These show under the Together AI
problem set in the pad's top bar. Statements are paraphrased from FastPrep's
reports; each entry's starters are the stub the report says you're handed.
"""
from bank_a import P, q

PARTITIONS = P(
    "ta-balanced-partitions", "Balanced File Partitions",
    "Rebuild lines from arbitrary chunks → split into balanced parts",
    "Reported Together AI phone screen (FastPrep, new-grad level). The report lists no follow-ups.",
    q("A text file arrives as an ordered array of string chunks. Chunk boundaries can fall anywhere, "
      "including in the middle of a line. Treat the chunks as one file and split it into exactly "
      "<code>partCount</code> consecutive parts."),
    [
        ("Split it", """
<pre class="treebox">splitFileIntoBalancedParts(String[] chunks, int partCount) → String[]</pre>
<p><b>Lines</b></p>
<ul>
<li>A newline ends a line and isn't part of that line's text.</li>
<li>A final nonempty fragment with no trailing newline still counts as a line.</li>
<li>A trailing newline doesn't create an extra empty line.</li>
</ul>
<p><b>Parts</b></p>
<ul>
<li>No line is split across two parts.</li>
<li>Any two parts' line counts differ by at most one; earlier parts get the extra lines.</li>
<li>A part is its lines joined with <code>\\n</code>. A part with no lines is <code>""</code>, and you always return exactly <code>partCount</code> parts.</li>
</ul>
<pre class="treebox">chunks = ["alpha\\nbe", "ta\\ngamma\\n"], partCount = 2
→ ["alpha\\nbeta", "gamma"]     // "beta" crosses a chunk boundary

chunks = ["a\\nb"], partCount = 4
→ ["a", "b", "", ""]</pre>
<p>Up to 100,000 chunks, 1,000,000 characters in total, and 100,000 parts. No <code>\\r</code> characters.</p>"""),
    ],
    clarify=[
        ("Does an empty line in the middle count?", "Yes. <code>\"a\\n\\nb\"</code> has three lines: <code>a</code>, an empty line, and <code>b</code>. Only a final trailing newline doesn't add one."),
        ("What if the file is empty?", "Zero lines, so every part is <code>\"\"</code>."),
        ("What about a file that's just <code>\"\\n\"</code>?", "One empty line. The newline ends it, and there's nothing after it."),
        ("Can a chunk be empty?", "Yes. It just contributes nothing."),
        ("Can I hold the whole file in memory?", "Yes at these sizes. Be ready to say what you'd change if it were too big to."),
    ],
    nudges=[
        ("You split each chunk on its own",
         "Where does the line \"beta\" come from in the first example?",
         "A line can span chunks. Join the chunks first, or carry the unfinished fragment from one chunk into the next."),
        ("You used Java's split(\"\\n\")",
         "What does \"a\\n\\n\".split(\"\\n\") return?",
         "[\"a\"]: Java drops trailing empty strings. Use split(\"\\n\", -1), then drop only the one empty string a trailing newline leaves."),
        ("You build each part with += in a loop",
         "What does that cost over a million characters?",
         "Repeated string concatenation is quadratic. Use a StringBuilder or String.join."),
        ("Your part sizes are uneven or the extras land at the end",
         "With 7 lines and 3 parts, how many lines does each part get?",
         "3, 2, 2. Each part gets n / p lines, and the first n % p parts get one more."),
    ],
    solution="""
<div class="say"><span class="lbl">Approach</span><p>"Rebuild the file, split it into lines, then hand out lines in order: every part gets n / p lines, and the first n % p parts get one extra."</p></div>
<ol>
<li><b>Lines:</b> join the chunks (a StringBuilder in Java) and split on <code>\\n</code> keeping empty strings (<code>split("\\n", -1)</code> in Java). If the last element is empty, it came from a trailing newline, or from an empty file, so remove it.</li>
<li><b>Sizes:</b> <code>base = n / p</code>, <code>extra = n % p</code>. Part k gets <code>base + (k &lt; extra ? 1 : 0)</code> lines.</li>
<li><b>Parts:</b> walk an index through the lines and join each part's slice with <code>\\n</code>. Empty slices give <code>""</code>.</li>
</ol>
<p>Time and memory are O(L + p) for L characters and p parts.</p>
<p><b>If the file were too big to hold:</b> you can't know n without one pass, so do two streaming passes. First count newlines (plus one for a final unterminated fragment); then stream again, emitting lines into the current part and moving to the next part once it has its quota. Only one line and one part are ever in memory.</p>
<p><b>Edge cases to say out loud:</b> a line spanning several chunks, empty chunks, empty middle lines, no trailing newline, a trailing newline, an empty file, and more parts than lines.</p>""",
)

TIME_MAP = P(
    "ta-time-map", "Time-Indexed Key-Value Store",
    "SET a value at a timestamp → GET the latest value at or before a time",
    "Reported Together AI onsite question (FastPrep). The report lists no follow-ups; FastPrep filled in the operation format and the overwrite and missing-key rules.",
    q("Process a list of operations on a store that starts empty. Each key holds values at non-negative "
      "integer timestamps. Operations run in the order given, but timestamps can arrive in any order."),
    [
        ("SET and GET", """
<pre class="treebox">timeMap(String[][] operations) → String[]</pre>
<ul>
<li><code>["SET", key, timestamp, value]</code>: store <code>value</code> for <code>key</code> at <code>timestamp</code>. If the key already has a value at that exact timestamp, replace it. No output.</li>
<li><code>["GET", key, timestamp]</code>: the value for <code>key</code> at the largest stored timestamp that's ≤ the query timestamp, or <code>""</code> if there isn't one.</li>
</ul>
<p>Return the GET results in order.</p>
<pre class="treebox">SET model 4 v1;  SET model 9 v2;  GET model 7;  GET model 9
→ ["v1", "v2"]

SET k 10 late;  SET k 2 early;  GET k 5;  GET missing 99
→ ["early", ""]

SET a 3 old;  SET a 3 new;  GET a 3
→ ["new"]</pre>
<p>Up to 10,000 operations; timestamps from 0 to 10<sup>9</sup>.</p>"""),
    ],
    clarify=[
        ("Are timestamps strings in the input?", "Yes, every field is a string. Parse the timestamp as an integer; don't compare timestamps as strings."),
        ("Can a later SET use an earlier timestamp than one already stored?", "Yes. Timestamps for one key can arrive in any order."),
        ("What does GET return for a key that was never set?", "The empty string."),
        ("What if the query is earlier than every stored timestamp?", "The empty string."),
    ],
    nudges=[
        ("GET scans every version of the key",
         "How many versions can one key have, and how often is GET called?",
         "Keep each key's versions sorted by timestamp, so GET is a search for the last timestamp ≤ t."),
        ("You append each SET to a list and binary-search it",
         "What does the second example do to that list?",
         "Timestamps arrive out of order, so appending breaks the sorted order. Insert in place, or use a sorted map."),
        ("You compare timestamps as strings",
         "Is \"10\" less than \"9\"?",
         "As strings, yes. Parse them to integers."),
    ],
    solution="""
<div class="say"><span class="lbl">Approach</span><p>"Map each key to its versions sorted by timestamp. SET inserts or overwrites; GET finds the greatest timestamp ≤ t."</p></div>
<p><b>Java:</b> <code>HashMap&lt;String, TreeMap&lt;Integer, String&gt;&gt;</code>. SET is <code>computeIfAbsent(key, k -&gt; new TreeMap&lt;&gt;()).put(t, value)</code>, which overwrites the same timestamp for free. GET is <code>floorEntry(t)</code>: its value, or <code>""</code> if it's null or the key is missing. Both are O(log v) for v versions of the key.</p>
<p><b>Python:</b> per key, a sorted list of timestamps plus a dict from (key, timestamp) to value. SET does <code>bisect.insort</code> only for a new timestamp (O(v) because of the list shift; fine at 10<sup>4</sup> operations) and always updates the dict. GET does <code>bisect_right(ts, t) − 1</code>.</p>
<p><b>Worth saying:</b> if timestamps always increased you could append and binary-search an array: O(1) SET and better cache behaviour. Out-of-order arrivals are what force a sorted map. For a store that never deletes, memory grows with every version; mention keeping only the last N versions or a time-to-live if they ask about memory.</p>""",
)

GPU_DRAIN = P(
    "ta-gpu-drain", "GPU Capacity and Node Drain",
    "Which nodes fit a new pod → drain a node and reschedule its pods",
    "Reported Together AI phone screen (FastPrep, hard). The original report leaves the exact search, ordering and failure rules open; FastPrep's rules are used here.",
    q("You manage a cluster of GPU nodes. Node <code>i</code> is <code>nodeNames[i]</code> with "
      "<code>nodeGpus[i]</code> GPUs. Pod <code>j</code> is <code>podNames[j]</code>, needs "
      "<code>podGpuRequirements[j]</code> GPUs, and runs on node <code>podNodeIndices[j]</code>."),
    [
        ("Find capacity", """
<pre class="treebox">analyzeGpuCluster(
    String[] nodeNames,
    int[] nodeGpus,
    int[] podNodeIndices,
    String[] podNames,
    int[] podGpuRequirements,
    int newPodRequiredGpus,
    String deleteNodeName)
  → List&lt;List&lt;String&gt;&gt;</pre>
<p>Return two rows. The first row lists every node whose free GPUs (capacity minus its pods' usage) can fit a new pod needing <code>newPodRequiredGpus</code>, as <code>"nodeName:freeGpus"</code>, in node input order. Use the cluster as it is now, before any deletion. The second row comes in Part 2; leave it empty for now.</p>"""),
        ("Drain a node", """
<p>Delete the node named <code>deleteNodeName</code>. Its pods must be placed on the remaining nodes; pods already on remaining nodes don't move. The second row is <code>"podName:nodeName"</code> for each displaced pod, in original pod order, or exactly <code>["IMPOSSIBLE"]</code>.</p>
<ul>
<li>If any assignment that fits every node's capacity exists, you must find one.</li>
<li>Place displaced pods in descending order of GPUs needed, breaking ties by input order.</li>
<li>For each pod, try remaining nodes in input order, and return the first complete assignment found.</li>
</ul>
<pre class="treebox">nodes  node-1..node-5, 8 GPUs each
pods   a b c d e f g  on nodes 0 0 1 1 2 3 3
needs  2 4 4 4 4 2 2;  new pod needs 2;  delete node-2
→ [["node-1:2","node-3:4","node-4:4","node-5:8"],
   ["pod-c:node-3","pod-d:node-4"]]

nodes  node-a 8, node-b 6, node-gone 14
pods   pod-big 6, pod-left 4, pod-right 4, all on node-gone
new pod needs 7;  delete node-gone
→ [["node-a:8"],
   ["pod-big:node-b","pod-left:node-a","pod-right:node-a"]]

nodes  left 3, right 3, gone 4;  pod wide 4 on gone
new pod needs 3;  delete gone
→ [["left:3","right:3"], ["IMPOSSIBLE"]]</pre>
<p>At most 12 nodes and 60 pods; at most 10 pods run on the deleted node. Capacities and needs are 1 to 64.</p>"""),
    ],
    clarify=[
        ("Does the deleted node appear in the first row?", "Yes, if it fits: the first row describes the cluster before deletion."),
        ("Can I move pods that aren't on the deleted node?", "No. Only displaced pods move."),
        ("What if the deleted node has no pods?", "The second row is empty."),
        ("Is the new pod from the first row placed before the drain?", "No. It's a separate question; it doesn't use any capacity."),
    ],
    nudges=[
        ("You place each pod on the first node that fits and stop",
         "Trace the second example that way. Where does it get stuck?",
         "Greedy puts pod-big on node-a, and then one 4-GPU pod has nowhere to go even though an assignment exists. You need to search, and undo a choice when it leads to a dead end."),
        ("Your search tries every node for every pod with no pruning",
         "Two nodes have the same free GPUs right now. Is trying the second one any different from trying the first?",
         "No: the rest of the search would go exactly the same, so skip it. Also stop early if the GPUs still needed exceed the free GPUs left."),
        ("You output pods in the order you placed them",
         "Which order does the second row use?",
         "Original pod order. Search in sorted order, but record each pod's node and print by input index."),
    ],
    solution="""
<div class="say"><span class="lbl">Approach</span><p>"Compute free GPUs per node for the first row. For the drain, backtrack over the displaced pods in the required order, trying nodes in input order, and undo a placement when the rest can't be completed."</p></div>
<ol>
<li><b>Free capacity:</b> <code>free[i] = nodeGpus[i]</code>, minus each pod's need on its node. The first row is every node with <code>free[i] ≥ newPodRequiredGpus</code>, in node order. O(nodes + pods).</li>
<li><b>Displaced pods:</b> the pods on the deleted node, sorted by need descending, then input index.</li>
<li><b>Search:</b> <code>place(k)</code> returns true once all displaced pods are placed. For pod k, for each remaining node in input order with enough free GPUs: subtract, record it, recurse, and if that fails, add it back and try the next node. Return false if no node works.</li>
<li><b>Output:</b> by original pod order, or <code>["IMPOSSIBLE"]</code>.</li>
</ol>
<p><b>Why largest first:</b> big pods have the fewest options, so failing early on them prunes the most.</p>
<p><b>Pruning that doesn't change the answer:</b> at one level of the search, skip a node whose free GPUs equal those of a node you already tried for this pod. The subtree would be identical, and since the earlier one failed, this one would too, so the first complete assignment is unchanged. Also return false as soon as the total still needed exceeds the total free.</p>
<p><b>Cost:</b> worst case is exponential, O(N<sup>D</sup>) for N remaining nodes and D displaced pods. That's acceptable only because D ≤ 10. It's bin packing, which is NP-hard, so say why an exact search is justified here and what you'd do at scale: a greedy heuristic such as best-fit decreasing, accepting that it can fail when an assignment exists.</p>""",
)

TOGETHER = [PARTITIONS, TIME_MAP, GPU_DRAIN]


# Starters: the stub each report says you're handed, plus a main that runs Example 1.
def _starters():
    S = {}
    S["ta-balanced-partitions"] = {
        "python": '''def split_file_into_balanced_parts(chunks, part_count):
    pass


if __name__ == "__main__":
    print(split_file_into_balanced_parts(["alpha\\nbe", "ta\\ngamma\\n"], 2))
''',
        "javascript": '''function splitFileIntoBalancedParts(chunks, partCount) {
}

console.log(JSON.stringify(
  splitFileIntoBalancedParts(["alpha\\nbe", "ta\\ngamma\\n"], 2)));
''',
        "java": '''import java.util.*;

public class Solution {
    public String[] splitFileIntoBalancedParts(String[] chunks,
                                               int partCount) {
        return new String[0];
    }

    public static void main(String[] args) {
        String[] out = new Solution().splitFileIntoBalancedParts(
            new String[]{"alpha\\nbe", "ta\\ngamma\\n"}, 2);
        for (String s : out) {
            System.out.println("[" + s.replace("\\n", "\\\\n") + "]");
        }
    }
}
''',
    }
    S["ta-time-map"] = {
        "python": '''def time_map(operations):
    pass


if __name__ == "__main__":
    print(time_map([
        ["SET", "model", "4", "v1"],
        ["SET", "model", "9", "v2"],
        ["GET", "model", "7"],
        ["GET", "model", "9"],
    ]))
''',
        "javascript": '''function timeMap(operations) {
}

console.log(JSON.stringify(timeMap([
  ["SET", "model", "4", "v1"],
  ["SET", "model", "9", "v2"],
  ["GET", "model", "7"],
  ["GET", "model", "9"],
])));
''',
        "java": '''import java.util.*;

public class Solution {
    public String[] timeMap(String[][] operations) {
        return new String[0];
    }

    public static void main(String[] args) {
        String[][] ops = {
            {"SET", "model", "4", "v1"},
            {"SET", "model", "9", "v2"},
            {"GET", "model", "7"},
            {"GET", "model", "9"},
        };
        System.out.println(Arrays.toString(new Solution().timeMap(ops)));
    }
}
''',
    }
    S["ta-gpu-drain"] = {
        "python": '''def analyze_gpu_cluster(node_names, node_gpus, pod_node_indices,
                        pod_names, pod_gpu_requirements,
                        new_pod_required_gpus, delete_node_name):
    pass


if __name__ == "__main__":
    print(analyze_gpu_cluster(
        ["node-1", "node-2", "node-3", "node-4", "node-5"],
        [8, 8, 8, 8, 8],
        [0, 0, 1, 1, 2, 3, 3],
        ["pod-a", "pod-b", "pod-c", "pod-d",
         "pod-e", "pod-f", "pod-g"],
        [2, 4, 4, 4, 4, 2, 2],
        2,
        "node-2",
    ))
''',
        "javascript": '''function analyzeGpuCluster(nodeNames, nodeGpus, podNodeIndices,
                           podNames, podGpuRequirements,
                           newPodRequiredGpus, deleteNodeName) {
}

console.log(JSON.stringify(analyzeGpuCluster(
  ["node-1", "node-2", "node-3", "node-4", "node-5"],
  [8, 8, 8, 8, 8],
  [0, 0, 1, 1, 2, 3, 3],
  ["pod-a", "pod-b", "pod-c", "pod-d",
   "pod-e", "pod-f", "pod-g"],
  [2, 4, 4, 4, 4, 2, 2],
  2,
  "node-2")));
''',
        "java": '''import java.util.*;

public class Solution {
    public List<List<String>> analyzeGpuCluster(
            String[] nodeNames, int[] nodeGpus,
            int[] podNodeIndices, String[] podNames,
            int[] podGpuRequirements,
            int newPodRequiredGpus, String deleteNodeName) {
        return new ArrayList<>();
    }

    public static void main(String[] args) {
        System.out.println(new Solution().analyzeGpuCluster(
            new String[]{"node-1", "node-2", "node-3",
                         "node-4", "node-5"},
            new int[]{8, 8, 8, 8, 8},
            new int[]{0, 0, 1, 1, 2, 3, 3},
            new String[]{"pod-a", "pod-b", "pod-c", "pod-d",
                         "pod-e", "pod-f", "pod-g"},
            new int[]{2, 4, 4, 4, 4, 2, 2},
            2,
            "node-2"));
    }
}
''',
    }
    return S


STARTERS = _starters()
