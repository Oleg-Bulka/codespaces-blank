import React, {useState} from 'react'
import Chat from './components/Chat'
import Wardrobe from './components/Wardrobe'
import Settings from './components/Settings'
export default function App(){
  const [tab, setTab] = useState('chat')
  return (
    <div className='app'>
      <header className='header'><h1>OutfitMe</h1></header>
      <main className='main'>
        {tab==='chat'&&<Chat />}
        {tab==='wardrobe'&&<Wardrobe />}
        {tab==='settings'&&<Settings />}
      </main>
      <nav className='nav'>
        <button onClick={()=>setTab('chat')}>Чат</button>
        <button onClick={()=>setTab('wardrobe')}>Гардероб</button>
        <button onClick={()=>setTab('settings')}>Настройки</button>
      </nav>
    </div>
  )
}
