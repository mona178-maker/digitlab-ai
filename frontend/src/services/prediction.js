const API_URL =
    import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

export async function predictDigit(imageFile) {
    const formData = new FormData();

    formData.append("file", imageFile);

    const response = await fetch(`${API_URL}/predict`, {
        method: "POST",
        body: formData,
    });

    if (!response.ok) {
        throw new Error("Prediction request failed");
    }

    return await response.json();
}