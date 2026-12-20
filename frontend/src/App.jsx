
import { useRef, useState, useEffect } from "react";

import {
  Sparkles,
  Pencil,
  FolderOpen,
  Cpu,
  LayoutDashboard,
  ChartNoAxesColumn,
  Layers,
  CheckCircle2,
  Activity,
  Trash2,
  Upload,
  BrainCircuit,
  Menu,
  X,
  LoaderCircle
} from "lucide-react";

import {
  ResponsiveContainer,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Cell
} from "recharts";

import { predictDigit } from "./services/prediction";

import "./App.css";


// ==========================================
// DRAWING CANVAS
// ==========================================

function DrawingCanvas({ onUseDrawing, onClear }) {

  const canvasRef = useRef(null);
  const drawing = useRef(false);

  useEffect(() => {

    const canvas = canvasRef.current;
    const ctx = canvas.getContext("2d");

    ctx.fillStyle = "#10091c";
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    ctx.strokeStyle = "#ffffff";
    ctx.lineWidth = 13;
    ctx.lineCap = "round";
    ctx.lineJoin = "round";

  }, []);

  const getPosition = (event) => {
    const canvas = canvasRef.current;
    const rect = canvas.getBoundingClientRect();

    const x = (event.clientX - rect.left) *
        (canvas.width / rect.width);

    const y = (event.clientY - rect.top) *
        (canvas.height / rect.height);

    const margin = 30;

    return {
        x: Math.max(margin, Math.min(x, canvas.width - margin)),
        y: Math.max(margin, Math.min(y, canvas.height - margin))
    };
};

  const startDrawing = (event) => {

    const canvas = canvasRef.current;

    canvas.setPointerCapture(event.pointerId);

    drawing.current = true;

    const ctx = canvas.getContext("2d");
    const pos = getPosition(event);

    ctx.beginPath();
    ctx.moveTo(pos.x, pos.y);

  };

  const draw = (event) => {

    if (!drawing.current) return;

    const ctx = canvasRef.current.getContext("2d");
    const pos = getPosition(event);

    ctx.lineTo(pos.x, pos.y);
    ctx.stroke();

  };

  const stopDrawing = () => {
    drawing.current = false;
  };

  const clearCanvas = () => {

    const canvas = canvasRef.current;
    const ctx = canvas.getContext("2d");

    ctx.fillStyle = "#10091c";
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    onClear();

  };

  const useDrawing = () => {

    const canvas = canvasRef.current;

    canvas.toBlob((blob) => {

      if (!blob) {
        alert("Could not process drawing.");
        return;
      }

      const file = new File(
        [blob],
        "digit-drawing.png",
        { type: "image/png" }
      );

      onUseDrawing(file);

    }, "image/png");

  };

  return (

    <div className="space-y-3">

      <canvas
        ref={canvasRef}
        width={600}
        height={300}
        className="drawing-canvas"
        onPointerDown={startDrawing}
        onPointerMove={draw}
        onPointerUp={stopDrawing}
        onPointerCancel={stopDrawing}
        onPointerLeave={stopDrawing}
        style={{ touchAction: "none" }}
      />

      <div className="flex gap-3">

        <button
          className="secondary-button"
          onClick={clearCanvas}
        >
          <Trash2 size={16} />
          Clear
        </button>

        <button
          className="gradient-button"
          onClick={useDrawing}
        >
          <CheckCircle2 size={17} />
          Use Drawing
        </button>

      </div>

    </div>

  );

}


// ==========================================
// MAIN APPLICATION
// ==========================================

function App() {

  const [page, setPage] = useState("recognition");

  const [inputMode, setInputMode] = useState("draw");

  const [image, setImage] = useState(null);

  const [selectedFile, setSelectedFile] = useState(null);

  const [prediction, setPrediction] = useState(null);

  const [loading, setLoading] = useState(false);

  const [error, setError] = useState("");

  const [mobileMenu, setMobileMenu] = useState(false);

  const fileInput = useRef(null);


  // Clean up preview URLs when the image changes.
  useEffect(() => {

    return () => {
      if (image) {
        URL.revokeObjectURL(image);
      }
    };

  }, [image]);


  // ========================================
  // IMAGE UPLOAD
  // ========================================

  const handleUpload = (event) => {

    const file = event.target.files[0];

    if (!file) return;

    if (!file.type.startsWith("image/")) {
      setError("Please select a valid image.");
      return;
    }

    if (file.size > 200 * 1024 * 1024) {
      setError("Image is too large.");
      return;
    }

    setSelectedFile(file);

    setImage(URL.createObjectURL(file));

    setPrediction(null);

    setError("");

    setInputMode("upload");

  };


  // ========================================
  // DRAWING INPUT
  // ========================================

  const handleDrawing = (file) => {

    setSelectedFile(file);

    setImage(URL.createObjectURL(file));

    setPrediction(null);

    setError("");

  };


  const handleClear = () => {

    setSelectedFile(null);

    setImage(null);

    setPrediction(null);

    setError("");

  };


  // ========================================
  // CNN PREDICTION
  // ========================================

  const handlePrediction = async () => {

    if (!selectedFile) {

      setError("Please draw or upload a digit first.");

      return;

    }

    try {

      setLoading(true);

      setError("");

      setPrediction(null);

      // Send image to FastAPI.
      const result = await predictDigit(selectedFile);

      setPrediction(result);

    } catch (err) {

      console.error("Prediction error:", err);

      setError(
        err.message || "Could not connect to prediction server."
      );

    } finally {

      setLoading(false);

    }

  };


  // ========================================
  // CONVERT MODEL PROBABILITIES FOR CHART
  // ========================================

  const probabilityData = prediction
    ? (() => {

        const values = prediction.probabilities;

        const scale = Math.max(...values) <= 1.00001 ? 100 : 1;

        return values.map((value, index) => ({

          digit: String(index),

          probability: Math.max(0, Number(value) * scale)

        }));

      })()
    : [];


  const confidence = prediction
    ? Number(prediction.confidence) *
      (Number(prediction.confidence) <= 1 ? 100 : 1)
    : 0;


  // ========================================
  // APPLICATION UI
  // ========================================

  return (

    <div className="app-shell">

      {/* Ambient background */}

      <div className="ambient ambient-one" />
      <div className="ambient ambient-two" />


      {/* SIDEBAR */}

      <aside className={`sidebar ${mobileMenu ? "sidebar-open" : ""}`}>

        <div className="brand">

          <div className="brand-icon">
            <Sparkles size={25} />
          </div>

          <div>
            <h2>DigitLab <span>AI</span></h2>
            <p>INTELLIGENT VISION STUDIO</p>
          </div>

          <button
            className="mobile-close"
            onClick={() => setMobileMenu(false)}
          >
            <X size={20} />
          </button>

        </div>


        <p className="section-label">WORKSPACE</p>


        <button
          className={`nav-button ${page === "recognition" ? "active" : ""}`}
          onClick={() => {
            setPage("recognition");
            setMobileMenu(false);
          }}
        >
          <LayoutDashboard size={19} />
          Digit Recognition
        </button>


        <button
          className={`nav-button ${page === "insights" ? "active" : ""}`}
          onClick={() => {
            setPage("insights");
            setMobileMenu(false);
          }}
        >
          <ChartNoAxesColumn size={19} />
          Model Insights
        </button>


        <div className="engine-card">

          <div className="engine-heading">
            <Cpu size={19} />
            Inference Engine
          </div>

          <div className="engine-status">
            <span className="status-dot" />
            CNN Model Ready
          </div>

          <p>TensorFlow · Local Inference</p>

        </div>


        <div className="sidebar-footer">
          DigitLab AI · v1.0
        </div>

      </aside>


      {/* MAIN CONTENT */}

      <main className="main-content">

        <button
          className="mobile-menu"
          onClick={() => setMobileMenu(true)}
        >
          <Menu />
        </button>


        {page === "recognition" ? (

          <>

            {/* PAGE HEADER */}

            <header className="page-header">

              <h1>
                Your Handwriting. Decoded by <span>AI.</span>
              </h1>

              <p>
                Draw or upload a handwritten digit and let the CNN recognize it.
              </p>

            </header>


            <div className="recognition-grid">


              {/* INPUT STUDIO */}

              <section className="glass-card">

                <div className="card-heading">

                  <div className="heading-icon">
                    <Pencil />
                  </div>

                  <div>
                    <h2>Input Studio</h2>
                    <p>Choose how you want to provide a digit.</p>
                  </div>

                </div>


                {/* INPUT MODE */}

                <div className="mode-switch">

                  <button
                    className={inputMode === "draw" ? "selected" : ""}
                    onClick={() => {
                      setInputMode("draw");
                      handleClear();
                    }}
                  >
                    <Pencil size={17} />
                    Draw a Digit
                  </button>


                  <button
                    className={inputMode === "upload" ? "selected" : ""}
                    onClick={() => {
                      setInputMode("upload");
                      handleClear();
                      fileInput.current?.click();
                    }}
                  >
                    <FolderOpen size={17} />
                    Upload Image
                  </button>

                </div>


                {/* FILE INPUT */}

                <input
                  ref={fileInput}
                  type="file"
                  accept="image/png,image/jpeg"
                  hidden
                  onChange={handleUpload}
                />


                {/* DRAWING CANVAS */}

                {inputMode === "draw" ? (

                  <>

                    <p className="helper-text">
                      Draw a single digit from 0 to 9, then click Use Drawing.
                    </p>

                    <DrawingCanvas
                      onUseDrawing={handleDrawing}
                      onClear={handleClear}
                    />

                  {/* PREVIEW OF SUBMITTED DRAWING */}
                  {image && (
                    <div className="drawing-preview">
                      <img
                        src={image}
                        alt="Your submitted drawing"
                        className="uploaded-preview"
                      />
                      <p>Your Drawing</p>
                    </div>
                  )}

                </>

                ) : (

                  /* UPLOAD AREA */

                  <div className="upload-area">

                    <Upload size={35} />

                    <h3>Upload your handwritten digit</h3>

                    <p>PNG or JPG supported</p>

                    <button
                      className="gradient-button"
                      onClick={() => fileInput.current?.click()}
                    >
                      Browse Files
                    </button>

                    {image && (

                      <img
                        src={image}
                        alt="Uploaded digit"
                        className="uploaded-preview"
                      />

                    )}

                  </div>

                )}


                


                {/* ERROR */}

                {error && (

                  <div className="prediction-placeholder">
                    {error}
                  </div>

                )}


                {/* RECOGNIZE BUTTON */}

                <button
                  className="recognize-button"
                  onClick={handlePrediction}
                  disabled={loading || !selectedFile}
                >

                  {loading ? (
                    <>
                      <LoaderCircle className="animate-spin" size={19} />
                      Processing Image...
                    </>
                  ) : (
                    <>
                      <Activity size={19} />
                      Recognize Digit
                    </>
                  )}

                </button>


              </section>



              {/* AI RECOGNITION */}

              <section className="glass-card">

                <div className="card-heading">

                  <div className="heading-icon">
                    <BrainCircuit />
                  </div>

                  <div>
                    <h2>AI Recognition</h2>
                    <p>Processed image and prediction results</p>
                  </div>

                </div>


                {!prediction ? (

                  <div className="empty-result">

                    <Sparkles size={24} />

                    <p>
                      {loading
                        ? "Your CNN is analyzing the image..."
                        : "Your prediction will appear here."}
                    </p>

                  </div>

                ) : (

                  <>

                    
{/* PREPROCESSED 28 × 28 IMAGE */}

{prediction.processed_image && (
    <div className="result-image-container">

        <img
            src={`data:image/png;base64,${prediction.processed_image}`}
            alt="Preprocessed 28 by 28 MNIST image"
            className="processed-preview"
        />

        <p className="processed-image-caption">
            Preprocessed Image · 28 × 28
        </p>

    </div>
)}



                    {/* PREDICTED DIGIT */}

                    <div className="placeholder-label">

                      <CheckCircle2 size={20} />

                      Predicted Digit: {prediction.predicted_digit}

                    </div>


                    {/* CONFIDENCE */}

                    <div className="confidence-card">

                      <p>Model Confidence</p>

                      <h2>{confidence.toFixed(2)}%</h2>

                    </div>


                    {/* PROBABILITY CHART */}

                    <h3 className="chart-heading">
                      Prediction Probabilities
                    </h3>


                    <div className="chart-container">

                      <ResponsiveContainer width="100%" height="100%">

                        <BarChart data={probabilityData}>

                          <CartesianGrid
                            strokeDasharray="3 3"
                            stroke="#ffffff18"
                          />

                          <XAxis
                            dataKey="digit"
                            stroke="#b8a9c8"
                          />

                          <YAxis
                            domain={[0, 100]}
                            stroke="#b8a9c8"
                          />

                          <Tooltip
                            formatter={(value) => [
                              `${Number(value).toFixed(2)}%`,
                              "Probability"
                            ]}
                            contentStyle={{
                              background: "#21132f",
                              border: "1px solid #765080",
                              borderRadius: "10px",
                              color: "#fff"
                            }}
                          />

                          <Bar
                            dataKey="probability"
                            radius={[5, 5, 0, 0]}
                          >

                            {probabilityData.map((entry) => (

                              <Cell
                                key={entry.digit}
                                fill={
                                  entry.digit === String(prediction.predicted_digit)
                                    ? "#ff9b61"
                                    : "#b46cc7"
                                }
                              />

                            ))}

                          </Bar>

                        </BarChart>

                      </ResponsiveContainer>

                    </div>

                  </>

                )}

              </section>

            </div>


            {/* WORKFLOW */}

            <section className="glass-card workflow-card">

              <div className="card-heading">

                <div className="heading-icon">
                  <Layers />
                </div>

                <div>

                  <h2>How It Works</h2>

                  <p>
                    Image Input → Grayscale → Background Correction
                    → Crop & Center → Normalize → CNN Prediction
                  </p>

                </div>

              </div>

            </section>

          </>

        ) : (


          /* =================================
             MODEL INSIGHTS
          ================================= */

          <>

            <header className="page-header">

              <h1>
                Model <span>Insights</span>
              </h1>

              <p>
                Performance of the models evaluated during development.
              </p>

            </header>


            <div className="metrics-grid">

              <div className="metric-card">
                <p>CNN Test Accuracy</p>
                <h2>98.72%</h2>
              </div>

              <div className="metric-card">
                <p>Input Resolution</p>
                <h2>28 × 28</h2>
              </div>

              <div className="metric-card">
                <p>Output Classes</p>
                <h2>10</h2>
              </div>

            </div>


            <section className="glass-card insights-card">

              <h2>Model Performance Comparison</h2>

              <div className="chart-container insights-chart">

                <ResponsiveContainer width="100%" height="100%">

                  <BarChart
                    data={[
                      { model: "Logistic Regression", accuracy: 92.62 },
                      { model: "Random Forest", accuracy: 97.04 },
                      { model: "SVM", accuracy: 97.67 },
                      { model: "MLP", accuracy: 97.25 },
                      { model: "CNN", accuracy: 98.72 }
                    ]}
                    layout="vertical"
                    margin={{ left: 25, right: 35 }}
                  >

                    <CartesianGrid
                      strokeDasharray="3 3"
                      stroke="#ffffff18"
                    />

                    <XAxis
                      type="number"
                      domain={[90, 100]}
                      stroke="#b8a9c8"
                    />

                    <YAxis
                      type="category"
                      dataKey="model"
                      width={145}
                      stroke="#b8a9c8"
                      tick={{ fontSize: 12 }}
                    />

                    <Tooltip
                      formatter={(value) => [
                        `${Number(value).toFixed(2)}%`,
                        "Accuracy"
                      ]}
                      contentStyle={{
                        background: "#21132f",
                        border: "1px solid #765080",
                        borderRadius: "10px",
                        color: "#fff"
                      }}
                    />

                    <Bar
                      dataKey="accuracy"
                      fill="#a77bc7"
                      radius={[0, 6, 6, 0]}
                    />

                  </BarChart>

                </ResponsiveContainer>

              </div>


              <p className="chart-note">

                SVM was trained on 20,000 samples. Training configurations
                differ, so this is not a fully controlled benchmark.

              </p>

            </section>


            <section className="glass-card architecture-card">

              <h2>CNN Architecture</h2>

              <div className="architecture-flow">

                {[
                  "Input 28×28×1",
                  "Conv2D · 32",
                  "MaxPooling",
                  "Conv2D · 64",
                  "MaxPooling",
                  "Flatten",
                  "Dense · 64",
                  "Softmax · 10"
                ].map((item) => (

                  <div key={item}>
                    {item}
                  </div>

                ))}

              </div>

              <p>
                The CNN outputs probabilities for digit classes 0–9.
              </p>

            </section>

          </>

        )}

      </main>

    </div>

  );

}

export default App;
