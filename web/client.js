document.getElementById("btn").addEventListener("click", async () => {
    const texte = document.getElementById("avis").value;
    const res = document.getElementById("resultat");
    
    const port = location.search === "?demo=1" ? 8016 : 8000;
    res.textContent = "Analyse en cours...";
    res.className = "loading";
    
    try {
        const reponse = await fetch("http://127.0.0.1:" + port + "/predict", {
            signal: AbortSignal.timeout(10000),
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ text: texte })
        });
        
        if (!reponse.ok) {
            res.className = "error";
            res.textContent = reponse.status === 422
                ? "Saisissez un avis non vide de 2 000 caractères maximum."
                : "Erreur du serveur (" + reponse.status + ").";
            return;
        }
        
        const data = await reponse.json();
        res.textContent = "Verdict : " + data.label + " (" + (data.score * 100).toFixed(1) + "%)";
        res.className = "";
    } catch (e) {
        res.textContent = "Erreur : API injoignable.";
        res.className = "error";
    }
});
