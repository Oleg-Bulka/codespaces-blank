import React, {useState} from 'react'
import axios from 'axios'

const categories = ['Верхняя одежда','Кофты','Верх (футболки/рубашки)','Аксессуары','Обувь','Головные уборы','Сумки/рюкзаки']

export default function ItemForm({onClose, ownerId}){
  const [category,setCategory]=useState(categories[0])
  const [style,setStyle]=useState('casual')
  const [front,setFront]=useState(null)
  const [back,setBack]=useState(null)
  const [tmin,setTmin]=useState(0)
  const [tmax,setTmax]=useState(15)
  const [loading,setLoading]=useState(false)

  async function submit(e){
  e.preventDefault();
  if (!front || !back) return alert('Загрузите front и back фото');

  const fd = new FormData();
  fd.append("owner_tg_id", ownerId);
  fd.append("category", category);
  fd.append("style", style);
  fd.append("thermo_min", tmin);
  fd.append("thermo_max", tmax);
  fd.append("front", front);
  fd.append("back", back);

  setLoading(true);

  try {
    await axios.post(
      "http://88.218.122.181:8000/api/items",
      fd,
      { headers: { "Content-Type": "multipart/form-data" } }
    );

    // закрываем форму и обновляем гардероб
    onClose();
  } catch (e) {
    alert("Ошибка: " + (e.response?.data?.detail || e.message));
  }

  setLoading(false);
}


  return (
    <div className='modal'>
      <form onSubmit={submit} className='form'>
        <h3>Добавить вещь</h3>
        <label>Категория:
          <select value={category} onChange={e=>setCategory(e.target.value)}>
            {categories.map(c=>(<option key={c} value={c}>{c}</option>))}
          </select>
        </label>
        <label>Стиль:
          <select value={style} onChange={e=>setStyle(e.target.value)}>
            <option value='casual'>casual</option>
            <option value='sport'>sport</option>
            <option value='classic'>classic</option>
            <option value='streetwear'>streetwear</option>
            <option value='minimal'>minimal</option>
          </select>
        </label>
        <label>Thermo min<input type='number' value={tmin} onChange={e=>setTmin(Number(e.target.value))} /></label>
        <label>Thermo max<input type='number' value={tmax} onChange={e=>setTmax(Number(e.target.value))} /></label>
        <label>Front photo<input type='file' accept='image/*' onChange={e=>setFront(e.target.files[0])} /></label>
        <label>Back photo<input type='file' accept='image/*' onChange={e=>setBack(e.target.files[0])} /></label>
        <div style={{display:'flex',gap:8}}>
          <button type='submit' disabled={loading}>{loading? 'Загрузка...':'Добавить'}</button>
          <button type='button' onClick={onClose}>Отмена</button>
        </div>
      </form>
    </div>
  )
}
