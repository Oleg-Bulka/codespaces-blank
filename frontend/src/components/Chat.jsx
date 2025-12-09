import React, {useState} from 'react'
import axios from 'axios'
export default function Chat(){
  const [prompt,setPrompt]=useState('')
  const [messages,setMessages]=useState([])
  const [style,setStyle]=useState('')
  async function send(){
    if(!prompt) return
    setMessages(m=>[...m,{from:'user',text:prompt}])
    setPrompt('')
    try{
     const res = await axios.post("http://88.218.122.181:8000/api/chat", {
  owner_tg_id: 0,
  prompt: prompt,
  desired_style: style || null
})


      setMessages(m=>[...m,{from:'bot',text:res.data.answer}])
    }catch(e){
      setMessages(m=>[...m,{from:'bot',text:'Ошибка: '+(e.response?.data?.detail||e.message)}])
    }
  }
  return (
    <div className='panel'>
      <div className='messages'>{messages.map((m,i)=>(<div key={i} className={'msg '+m.from}>{m.text}</div>))}</div>
      <div className='composer'>
        <input value={prompt} onChange={e=>setPrompt(e.target.value)} placeholder='Напиши стилисту...' />
        <select value={style} onChange={e=>setStyle(e.target.value)}>
          <option value=''>— стиль (необязательно) —</option>
          <option value='casual'>casual</option>
          <option value='sport'>sport</option>
          <option value='classic'>classic</option>
          <option value='streetwear'>streetwear</option>
          <option value='minimal'>minimal</option>
        </select>
        <button onClick={send}>Отправить</button>
      </div>
    </div>
  )
}
