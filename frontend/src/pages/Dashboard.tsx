import { useEffect, useState } from 'react'
import { api } from '../lib/api'
import { ResponsiveContainer, AreaChart, Area, Tooltip, XAxis, YAxis } from 'recharts'

export default function Dashboard(){
  const [kpi, setKpi] = useState<{total_sales:number,total_profit:number,top_products:{pid:number,qty:number}[]}>()
  useEffect(()=>{ api.get('/reports/kpi').then(r=>setKpi(r.data)) },[])

  const data = [
    {name:'Ventes', value: kpi?.total_sales||0},
    {name:'Profit', value: kpi?.total_profit||0}
  ]

  return (
    <div className="p-6 space-y-6">
      <h1 className="text-2xl font-bold">Tableau de bord</h1>
      <div className="grid sm:grid-cols-2 gap-4">
        <div className="rounded-2xl p-4 bg-white shadow">
          <h2 className="font-semibold">Chiffres</h2>
          <ResponsiveContainer width="100%" height={160}>
            <AreaChart data={data}>
              <XAxis dataKey="name" /><YAxis /><Tooltip />
              <Area dataKey="value" />
            </AreaChart>
          </ResponsiveContainer>
        </div>
        <div className="rounded-2xl p-4 bg-white shadow">
          <h2 className="font-semibold">Top produits</h2>
          <ul className="list-disc pl-6">
            {kpi?.top_products?.map((t)=> (
              <li key={t.pid}>Produit #{t.pid} — {t.qty}</li>
            ))}
          </ul>
        </div>
      </div>
    </div>
  )
}