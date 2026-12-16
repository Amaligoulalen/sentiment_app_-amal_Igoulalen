import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import test from "node:test";
import vm from "node:vm";

const script = readFileSync(new URL("./client.js", import.meta.url), "utf8");
for (const [status, expected] of [[200, /POSITIVE.*95.0/], [422, /non vide/],
                                 [503, /503/], [0, /injoignable/]]) {
    test("Analyse HTTP " + status, async () => {
        const btn = {addEventListener(_, f) { this.click = f; }};
        const elements = {btn, avis: {value: "Excellent"}, resultat: {}};
        let request;
        const fetch = async (url, options) => {
            request = [url, JSON.parse(options.body)];
            if (!status) throw new Error("offline");
            return {status, ok: status === 200, json: async () => ({label: "POSITIVE", score: 0.95})};
        };
        vm.runInNewContext(script, {
            document: {getElementById: id => elements[id]}, location: {search: "?demo=1"},
            AbortSignal, fetch
        });
        await btn.click();
        assert.deepEqual(request, ["http://127.0.0.1:8016/predict", {text: "Excellent"}]);
        assert.match(elements.resultat.textContent, expected);
    });
}
