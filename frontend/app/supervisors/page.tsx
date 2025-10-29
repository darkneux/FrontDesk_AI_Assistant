"use client"

import { useState, useEffect } from "react"
import { Card } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { Users, Mail, Phone, MapPin } from "lucide-react"
import { fetchSupervisors } from "@/lib/api"

interface Supervisor {
  id: string
  name: string
  role: string
  department: string
  email: string
  phone: string
  location: string
  status: string
  activeTickets: number
  resolvedToday: number
}

export default function SupervisorsPage() {
  const [supervisors, setSupervisors] = useState<Supervisor[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const loadSupervisors = async () => {
      try {
        const data = await fetchSupervisors()
        setSupervisors(data.map((user: any) => ({
          id: user.id.toString(),
          name: user.name || user.full_name || user.username,
          role: user.is_supervisor ? "Supervisor" : "Agent",
          department: "Customer Support",
          email: user.email || "",
          phone: user.phone || "",
          location: user.location || "",
          status: user.status || "active",
          activeTickets: user.activeTickets || 0,
          resolvedToday: user.resolvedToday || 0,
        })))
      } catch (error) {
        console.error("Failed to load supervisors:", error)
      } finally {
        setLoading(false)
      }
    }
    loadSupervisors()
  }, [])

  return (
    <div className="p-8 space-y-8">
      <div className="space-y-6">
        <div className="flex items-center justify-between">
          <button className="px-4 py-2 bg-primary text-primary-foreground rounded-lg hover:bg-primary/90 transition-colors">
            Add Supervisor
          </button>
        </div>

        {loading ? (
          <div className="text-center py-12">
            <p className="text-muted-foreground">Loading supervisors...</p>
          </div>
        ) : supervisors.length === 0 ? (
          <div className="text-center py-12">
            <p className="text-muted-foreground">No supervisors found. Add one to get started.</p>
          </div>
        ) : (
          <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
            {supervisors.map((supervisor) => (
            <Card key={supervisor.id} className="p-6 hover:shadow-lg transition-shadow">
              <div className="space-y-4">
                <div className="flex items-start justify-between">
                  <div className="flex items-center gap-3">
                    <div className="w-12 h-12 rounded-full bg-gradient-to-br from-primary to-accent flex items-center justify-center">
                      <Users className="w-6 h-6 text-white" />
                    </div>
                    <div>
                      <h3 className="font-semibold">{supervisor.name}</h3>
                      <p className="text-sm text-muted-foreground">{supervisor.role}</p>
                    </div>
                  </div>
                  <Badge className={supervisor.status === "active" ? "bg-green-500/10 text-green-500" : "bg-yellow-500/10 text-yellow-500"}>
                    {supervisor.status}
                  </Badge>
                </div>

                <div className="space-y-2 text-sm">
                  <div className="flex items-center gap-2 text-muted-foreground">
                    <Mail className="w-4 h-4" />
                    <span>{supervisor.email}</span>
                  </div>
                  <div className="flex items-center gap-2 text-muted-foreground">
                    <Phone className="w-4 h-4" />
                    <span>{supervisor.phone}</span>
                  </div>
                  <div className="flex items-center gap-2 text-muted-foreground">
                    <MapPin className="w-4 h-4" />
                    <span>{supervisor.location}</span>
                  </div>
                </div>

                <div className="pt-4 border-t grid grid-cols-2 gap-4 text-center">
                  <div>
                    <div className="text-2xl font-bold text-primary">{supervisor.activeTickets}</div>
                    <div className="text-xs text-muted-foreground">Active Tickets</div>
                  </div>
                  <div>
                    <div className="text-2xl font-bold text-green-500">{supervisor.resolvedToday}</div>
                    <div className="text-xs text-muted-foreground">Resolved Today</div>
                  </div>
                </div>
              </div>
            </Card>
          ))}
          </div>
        )}
      </div>
    </div>
  )
}
