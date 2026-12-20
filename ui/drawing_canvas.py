import streamlit as st

CANVAS_HTML = """
<div class="digit-canvas">
    <canvas id="digit-pad" width="280" height="280"></canvas>

    <div class="canvas-actions">
        <button id="clear-pad" type="button">Clear</button>
        <button id="submit-pad" type="button">Use Drawing</button>
    </div>
</div>
"""

CANVAS_CSS = """
.digit-canvas {
    width: 100%;
    max-width: 320px;
    font-family: sans-serif;
}

#digit-pad {
    display: block;
    width: 100%;
    max-width: 280px;
    aspect-ratio: 1;
    background: white;
    border: 1px solid #aaa;
    border-radius: 12px;
    cursor: crosshair;
    touch-action: none;
}

.canvas-actions {
    display: flex;
    gap: 10px;
    margin-top: 12px;
}

.canvas-actions button {
    padding: 10px 16px;
    border-radius: 8px;
    border: 1px solid #aaa;
    background: #e5e5e5;
    color: #222;
    cursor: pointer;
    font-weight: 600;
}

#submit-pad {
    background: #333;
    color: white;
    border-color: #333;
}
"""

CANVAS_JS = """
export default function(component) {
    const { parentElement, setTriggerValue } = component;

    const canvas = parentElement.querySelector("#digit-pad");
    const ctx = canvas.getContext("2d");
    const clearButton = parentElement.querySelector("#clear-pad");
    const submitButton = parentElement.querySelector("#submit-pad");

    ctx.fillStyle = "white";
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    ctx.strokeStyle = "black";
    ctx.lineWidth = 18;
    ctx.lineCap = "round";
    ctx.lineJoin = "round";

    let drawing = false;

    function getPosition(event) {
        const rect = canvas.getBoundingClientRect();

        return {
            x: (event.clientX - rect.left) * canvas.width / rect.width,
            y: (event.clientY - rect.top) * canvas.height / rect.height
        };
    }

    canvas.onpointerdown = (event) => {
        drawing = true;
        canvas.setPointerCapture(event.pointerId);

        const p = getPosition(event);
        ctx.beginPath();
        ctx.moveTo(p.x, p.y);
        ctx.lineTo(p.x, p.y);
        ctx.stroke();
    };

    canvas.onpointermove = (event) => {
        if (!drawing) return;

        const p = getPosition(event);
        ctx.lineTo(p.x, p.y);
        ctx.stroke();
    };

    canvas.onpointerup = () => {
        drawing = false;
    };

    canvas.onpointercancel = () => {
        drawing = false;
    };

    clearButton.onclick = () => {
        ctx.fillStyle = "white";
        ctx.fillRect(0, 0, canvas.width, canvas.height);
    };

    submitButton.onclick = () => {
        const image = canvas.toDataURL("image/png");
        setTriggerValue("submitted", image);
    };
}
"""

drawing_component = st.components.v2.component(
    "digitlab_drawing_canvas",
    html=CANVAS_HTML,
    css=CANVAS_CSS,
    js=CANVAS_JS,
)


def drawing_canvas():
    return drawing_component(
        key="digitlab_canvas",
        on_submitted_change=lambda: None,
    )