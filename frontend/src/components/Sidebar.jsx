
import {
  BrainCircuit,
  LayoutDashboard,
  Scan,
  Sun,
  Moon,
  Monitor,
  Settings
} from "lucide-react";

export default function Sidebar({ page, setPage, theme, setTheme }) {
  return (
    <aside className="sidebar">
      <div className="brand">
        <div className="brand-icon">
          <BrainCircuit size={25} />
        </div>

        <div>
          <h2>DigitLab <span>AI</span></h2>
          <p>INTELLIGENT VISION STUDIO</p>
        </div>
      </div>

      <div className="sidebar-label">WORKSPACE</div>

      <nav className="navigation">
        <button
          className={page === "recognition" ? "nav-item active" : "nav-item"}
          onClick={() => setPage("recognition")}
        >
          <Scan size={19} />
          Digit Recognition
        </button>

        <button
          className={page === "insights" ? "nav-item active" : "nav-item"}
          onClick={() => setPage("insights")}
        >
          <LayoutDashboard size={19} />
          Model Insights
        </button>
      </nav>

      <div className="appearance">
        <div className="sidebar-label">APPEARANCE</div>

        <div className="theme-options">
          <button
            className={theme === "light" ? "theme-option selected" : "theme-option"}
            onClick={() => setTheme("light")}
            aria-label="Light theme"
          >
            <Sun size={17} />
          </button>

          <button
            className={theme === "dark" ? "theme-option selected" : "theme-option"}
            onClick={() => setTheme("dark")}
            aria-label="Dark theme"
          >
            <Moon size={17} />
          </button>

          <button
            className={theme === "system" ? "theme-option selected" : "theme-option"}
            onClick={() => setTheme("system")}
            aria-label="System theme"
          >
            <Monitor size={17} />
          </button>
        </div>
      </div>

      <div className="engine-card">
        <div className="engine-heading">
          <BrainCircuit size={18} />
          Inference Engine
        </div>

        <div className="engine-status">
          <span className="status-dot" />
          CNN Model Ready
        </div>

        <p>TensorFlow · Local Inference</p>
      </div>

      <div className="sidebar-footer">
        <Settings size={15} />
        DigitLab AI · v2.0
      </div>
    </aside>
  );
}
