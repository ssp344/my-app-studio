import { env, pipeline } from "./model-runtime/transformers.min.js";

env.allowLocalModels = false;
env.backends.onnx.wasm.numThreads = 1;
env.backends.onnx.wasm.wasmPaths = new URL("./model-runtime/", self.location.href).href;

self.onmessage = async ({data}) => {
  try {
    const generator = await pipeline("text2text-generation", "Xenova/flan-t5-small", {
      revision: "311454e83bc784267fd7eef5940ee854144abbec",
      quantized: true,
    });
    const facts = data.paths.filter(edge => data.passages.some(p => p.id === edge.chunk_id));
    const context = facts.length
      ? facts.map(edge => edge.subject.replaceAll("_", " ") + " " + edge.relation.replaceAll("_", " ") + ": " + edge.object).join("\n")
      : data.passages.map(p => p.text).join("\n");
    const result = await generator(
      "Read the context and answer the question.\nContext: " + context + "\nQuestion: " + data.question,
      { max_new_tokens: 64, do_sample: false },
    );
    const answer = result[0].generated_text.trim();
    if (!answer) throw new Error("Empty response");
    self.postMessage({answer});
  } catch {
    self.postMessage({error: "The browser could not load or run the model. Your source excerpts are available below."});
  }
};
