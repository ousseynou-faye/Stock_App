// stock-app/frontend/src/App.tsx
import React from 'react' 
import { BrowserRouter, Route, Routes, Navigate } from 'react-router-dom'
import Login from './pages/Login'
import Dashboard from './pages/Dashboard'

const Private = ({children}:{children: JSX.Element}) => {
  const t = localStorage.getItem('token')
  return t ? children : <Navigate to="/login" />
}

export default function App(){
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/login" element={<Login/>} />
        <Route path="/" element={<Private><Dashboard/></Private>} />
      </Routes>
    </BrowserRouter>
  )
}