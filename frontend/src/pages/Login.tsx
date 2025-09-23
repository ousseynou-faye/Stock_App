// frontend/src/pages/Login.tsx
import { useState } from 'react'
import { api } from '../lib/api'
import { useNavigate } from 'react-router-dom'

export default function Login(){
  const [email,setEmail] = useState('');
  const [password,setPassword] = useState('');
  const nav = useNavigate()

  const submit = async (e: React.FormEvent) => {
    e.preventDefault()
    const { data } = await api.post('/auth/login', { email, password })
    localStorage.setItem('token', data.access_token)
    nav('/')
  }

  return (
    <div className="min-h-screen grid place-items-center bg-brand-50">
      <form onSubmit={submit} className="bg-white p-8 rounded-2xl shadow w-96 space-y-4">
        <h1 className="text-2xl font-bold text-brand-700">Connexion</h1>
        <input className="input" placeholder="Email" value={email} onChange={e=>setEmail(e.target.value)} />
        <input className="input" placeholder="Mot de passe" type="password" value={password} onChange={e=>setPassword(e.target.value)} />
        <button className="btn-primary w-full">Se connecter</button>
      </form>
    </div>
  )
}