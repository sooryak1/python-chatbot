import { useState} from 'react'
export default function App(){
  const [message,setMessage]=useState("")
  const [response,setResponse]=useState("")
  async function callApi(){
    const response=await fetch("http://127.0.0.1:8000/chat",
         {
          method:"POST",
          headers:{
            "Content-Type":"application/json"
          },
          body:JSON.stringify({
            user_message:message
          })
         })
  const data=await response.json()
  setResponse(data.response)
  }
  return(
    <div>
      <h1>Python Chatbot</h1>
      <input type="text" placeholder="Type a message" value={message}
      onChange={(e)=>setMessage(e.target.value)}/>
      <button onClick={callApi}>Send</button>

      <p>{response}</p>
    </div>
  )
}