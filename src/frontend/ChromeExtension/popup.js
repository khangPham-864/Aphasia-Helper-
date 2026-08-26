async function simplify(blocks, url_domain) {
  const response = await fetch("http://127.0.0.1:8765/transform", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ url_domain, blocks })
  });
  if (!response.ok) {
    throw new Error("DemoProgram could not transform");
  }
  return response.json();
}

document.getElementById("simplifyBtn").addEventListener("click", async function () {
  const resultEl = document.getElementById("result");
  resultEl.textContent = "Working…";
  try {
    const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
    const extracted = await chrome.tabs.sendMessage(tab.id, { type: "extract-blocks" });
    const data = await simplify(extracted.blocks, extracted.url_domain);
    await chrome.tabs.sendMessage(tab.id, { type: "draw-hci", data: data });
    const passed = data.compliance_passed ? "passed" : "failed";
    resultEl.textContent = "Transformed " + extracted.blocks.length + " blocks (" + passed + ")";
  } catch (err) {
    resultEl.textContent = "DemoProgram could not transform";
  }
});
