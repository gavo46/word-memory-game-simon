function startSequence(sequence, time) {
    const words = sequence.split(",");
    let i = 0;

    const display = document.getElementById("sequence");
    const inputDiv = document.getElementById("input");

    function showNext() {
        if (i < words.length) {
            display.innerText = words[i];
            i++;
            setTimeout(showNext, time * 600);
        } else {
            setTimeout(() => {
                display.style.display = "none";
                inputDiv.style.display = "block";
            }, 500);
        }
    }

    showNext();
}