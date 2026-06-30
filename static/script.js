async function translateDNA() {
    const dna = document.getElementById("dnaSequence").value;

    const response = await fetch("/translate", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            dna: dna
        })
    });

    const data = await response.json();

    document.getElementById("output").innerHTML = data.protein;
}