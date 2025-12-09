import React from 'react'
export default function Settings(){
  return (
    <div className='panel'>
      <h3>Настройки</h3>
      <p>Имя и город синхронизируются с Telegram (при первом взаимодействии). В WebApp позже добавим редактирование.</p>
      <button onClick={()=>alert('Сохранено (симуляция)')}>Сохранить</button>
    </div>
  )
}
