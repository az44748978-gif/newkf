
import { useState } from "react";
import { askQuestion } from "./api";

export default function ChatWindow() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");

  const sendMessage = async () => {
    const userMsg = { sender: "user", text: input };
    setMessages([...messages, userMsg]);
    const res = await askQuestion(input);
    setMessages([...messages, userMsg, { sender: "agent", text: res.answer }]);
    setInput("");
  };

  return (
    <div className="p-4 border rounded">
      <div className="h-64 overflow-y-auto mb-2">
        {messages.map((msg, idx) => (
          <div key={idx} className={msg.sender === "user" ? "text-right" : "text-left"}>
            {msg.text}
          </div>
        ))}
      </div>
      <input value={input} onChange={e => setInput(e.target.value)} className="border p-1 w-full" />
      <button onClick={sendMessage} className="bg-blue-500 text-white p-1 mt-2 w-full">发送</button>
    </div>
  );
}
