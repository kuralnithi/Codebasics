import { useState } from "react"
import { motion } from "framer-motion"
import "./App.css"

type JokeResponse = {
  topic: string
  joke: string
}

function App() {
  const [topic, setTopic] = useState("")
  const [joke, setJoke] = useState("")
  const [loading, setLoading] = useState(false)
  const [step, setStep] = useState(0)

  const sleep = (ms: number) => new Promise(r => setTimeout(r, ms))

  const generateJoke = async () => {
    if (!topic) return

    setLoading(true)
    setJoke("")
    setStep(1)

    try {
      await sleep(600)
      setStep(2)

      await sleep(600)

      const response = await fetch(
        `http://127.0.0.1:8000/joke?topic=${topic}`
      )

      setStep(3)

      await sleep(600)

      const data: JokeResponse = await response.json()

      setStep(4)

      await sleep(400)

      setJoke(data.joke)
    } catch {
      setJoke("Failed to fetch joke")
    }

    setLoading(false)
  }

  const steps = [
    "Frontend Sending Request",
    "FastAPI Processing",
    "Groq AI Generating Joke",
    "Response Returned"
  ]

  return (
    <div className="app-bg">

      {/* MAIN AI CARD */}

      <div className="glass-container">

        <h2 className="title">🤖 AI Joke Generator</h2>

        <div className="input-group modern-input">

          <input
            className="form-control"
            value={topic}
            onChange={(e) => setTopic(e.target.value)}
            placeholder="Try: Python, AI, Cats..."
          />

          <button
            className="btn generate-btn"
            onClick={generateJoke}
          >
            Generate
          </button>

        </div>

        {joke && (
          <motion.div
            className="joke-card"
            initial={{ opacity: 0, scale: 0.9 }}
            animate={{ opacity: 1, scale: 1 }}
          >
            {joke}
          </motion.div>
        )}

      </div>


      {/* RIGHT SIDE FLOW ANIMATION */}

      <div className="flow-side-panel">

        <h4 className="flow-title">🔄 Request Flow</h4>

        {steps.map((text, index) => (

          <motion.div
            key={index}
            className="flow-step"
            initial={{ opacity: 0, x: 20 }}
            animate={{
              opacity: step > index ? 1 : 0.3,
              x: step > index ? 0 : 20
            }}
            transition={{ duration: 0.4 }}
          >
            {step > index ? "✅" : "⏳"} {text}
          </motion.div>

        ))}

      </div>


      {/* TECH STACK */}

      <motion.div
        className="tech-section-bottom"
        initial={{ opacity: 0, y: 40 }}
        animate={{ opacity: 1, y: 0 }}
      >

        <h4 className="tech-heading">⚙️ Tech Stack Used</h4>

        <div className="tech-grid">

          {[
            { title: "Frontend", tech: "React + TypeScript" },
            { title: "Backend", tech: "FastAPI" },
            { title: "AI Model", tech: "Groq LLM" },
            { title: "UI", tech: "Bootstrap" },
            { title: "Animation", tech: "Framer Motion" },
            { title: "Build Tool", tech: "Vite" },
          ].map((item, index) => (

            <motion.div
              key={index}
              className="tech-card"
              whileHover={{ scale: 1.07 }}
            >
              <span className="tech-title">{item.title}</span>
              <span className="tech-value">{item.tech}</span>
            </motion.div>

          ))}

        </div>

      </motion.div>

    </div>
  )
}

export default App