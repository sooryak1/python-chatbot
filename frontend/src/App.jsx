import { useState } from 'react'
import ReactMarkdown from "react-markdown";
export default function App() {
  const [message, setMessage] = useState("")
  const [messages, setMessages] = useState("")
  const [model, setModel] = useState("Gemini")
  async function callApi() {
    setMessages((prev) => [
      ...prev,
      {
        role: "user",
        text: message,
      },
    ]);

    const response = await fetch("http://127.0.0.1:8000/chat",
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          user_message: message,
          model: model
        })
      })
    const data = await response.json()
    setMessages((prev) => [
      ...prev,
      {
        role: "bot",
        text: data.response
      }
    ])
    setMessage("")
  }
  return (
    <div className="min-h-screen bg-white
    bg-gradient-to-br from-pink-100 via-white to-purple-100 flex flex-col items-center justify-center px-4">

      {/* Sparkle */}
      <div className="text-4xl mb-4">✦</div>

      {/* Heading */}
      <h1 className=" font-semibold mb-8">
        Ask our AI anything
      </h1>
      {messages && (
        <div className="w-full max-w-2xl mt-6 p-4 ">
          {messages.map((msg) => (
            <div>
              {msg.role == "user" ?
                <div className=" bg-blue-100  max-w-[70%] rounded-2xl p-2 mb-2 w-fit ml-auto"><ReactMarkdown>{msg.text}</ReactMarkdown></div> :
                <div className=" bg-gray-100 rounded-2xl p-2 mb-2 w-fit text-left"><ReactMarkdown>{msg.text}</ReactMarkdown></div>
              }
            </div>))}
        </div>
      )}

      <div className="w-full max-w-2xl flex items-center border border-gray-300 rounded-2xl px-4 py-3 shadow-sm">
        <input
          type="text"
          placeholder="Ask me anything..."
          value={message}
          onChange={(e) => setMessage(e.target.value)}
          className="flex-1 outline-none text-gray-700"
        />
        <select
          value={model}
          onChange={(e) => setModel(e.target.value)}
          className="text-sm bg-transparent outline-none text-gray-600 cursor-pointer"
        >
          <option value="gemini">Gemini</option>
          <option value="qwen">Qwen</option>
        </select>
        <button
          onClick={callApi}
          className="ml-3 bg-black text-white rounded-xl px-4 py-2 hover:bg-gray-800"
        >
          ➤
        </button>
      </div>

    </div>
  );
}