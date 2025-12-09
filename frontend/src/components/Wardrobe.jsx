import React, {useState, useEffect} from 'react'
import axios from 'axios'
import ItemForm from './ItemForm'

const categories = ['Верхняя одежда','Кофты','Верх (футболки/рубашки)','Аксессуары','Обувь','Головные уборы','Сумки/рюкзаки']

export default function Wardrobe(){
  const [items,setItems]=useState([])
  const [selectedCategory,setSelectedCategory]=useState(null)
  const [ownerId] = useState(0)
  const [showForm,setShowForm]=useState(false)

  useEffect(()=>{fetchItems()},[])
  async function fetchItems(){
    try{const res=await axios.get("http://88.218.122.181:8000/api/items", {
        params: { owner_tg_id: ownerId }
      }); setItems(res.data)}catch(e){console.error(e)}
  }

  return (
    <div className='panel'>
      <div style={{display:'flex',justifyContent:'space-between',alignItems:'center'}}>
        <h2>Гардероб</h2>
        <div>
          <button onClick={()=>setShowForm(true)}>Добавить вещь</button>
        </div>
      </div>

      {!selectedCategory && (
        <div className='grid'>{categories.map(c=>(<div key={c} className='card' onClick={()=>setSelectedCategory(c)}>{c}</div>))}</div>
      )}

      {selectedCategory && (
        <div>
          <button onClick={()=>setSelectedCategory(null)}>Назад</button>
          <h3>{selectedCategory}</h3>
          <div className='grid'>
            {items.filter(i=>i.category===selectedCategory).map(it=>(
              <div key={it.id} className='item'>
                <img src={it.image_front?.replace('./','/')} alt='' />
                <div><b>Стиль:</b> {it.style||'—'}</div>
                <div>{it.description}</div>
              </div>
            ))}
            {items.filter(i=>i.category===selectedCategory).length===0 && <div>В этой категории ещё нет вещей.</div>}
          </div>
        </div>
      )}

      {showForm && <ItemForm onClose={()=>{setShowForm(false); fetchItems()}} ownerId={0} />}
    </div>
  )
}
