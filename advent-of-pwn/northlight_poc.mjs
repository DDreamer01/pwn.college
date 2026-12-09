import WebSocket from "/challenge/node_modules/ws/wrapper.mjs";

const ws = new WebSocket("ws://127.0.0.1/ws");
let got = false;
ws.on("open", () => {
  ws.send(JSON.stringify({ c: "boot", id: "pocelf001", fresh: true, profile: { name: "Dreamer" } }));
});
ws.on("message", (data) => {
  let e;
  try { e = JSON.parse(data.toString()); } catch { return; }
  if (e.e === "init") {
    const x = e.me.x, y = e.me.y;
    console.log("INIT position:", x, y);
    const steps = "0".repeat(Math.max(0, y - 97));
    console.log("Walking north", steps.length, "steps through the Veil");
    ws.send(JSON.stringify({ c: "walk", x, y, dirs: steps }));
    ws.send(JSON.stringify({ c: "obj", id: 12 }));
  }
  if (e.e === "msg") {
    console.log("MSG:", e.text);
    if (e.text.includes("Stitched along the hem")) got = true;
  }
  if (e.e === "error") console.log("ERROR:", e.text);
  if (e.e === "bye") console.log("BYE:", e.text);
});
ws.on("error", (err) => console.log("WS ERROR:", err.message));
setTimeout(() => { ws.close(); process.exit(got ? 0 : 1); }, 18000);
