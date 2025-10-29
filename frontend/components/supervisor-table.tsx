"use client"

import { useState, useEffect } from "react"
import { Badge } from "@/components/ui/badge"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Star } from "lucide-react"
import { fetchSupervisors } from "@/lib/api"

interface Supervisor {
  id: string
  name: string
  avatar: string
  role: string
  resolved: number
  avgTime: string
  rating: number
  kbContributions: number
  status: "Active" | "On Break" | "Offline"
}

export function SupervisorTable() {
  const [supervisors, setSupervisors] = useState<Supervisor[]>([]);

  useEffect(() => {
    const getSupervisors = async () => {
      try {
        const users = await fetchSupervisors();
        // Map fetched users to Supervisor interface
        const formattedSupervisors: Supervisor[] = users.map((user: any) => {
          const username = user.username || user.name || user.email || `User-${user.id}`;
          const displayName = user.full_name || username || "Unknown User";
          const avatar = displayName.substring(0, 2).toUpperCase();
          
          return {
            id: user.id || `user-${Math.random()}`,
            name: displayName,
            avatar: avatar,
            role: user.is_supervisor ? "Supervisor" : "Agent",
            resolved: user.resolved_today || 0,
            avgTime: user.avg_time || "0 min",
            rating: user.rating || 0,
            kbContributions: user.kb_contributions || 0,
            status: user.status || "Offline",
          };
        });
        setSupervisors(formattedSupervisors);
      } catch (error) {
        console.error("Failed to fetch supervisors:", error);
      }
    };
    getSupervisors();
  }, []);

  const statusColors = {
    Active: "bg-green-100 text-green-800",
    "On Break": "bg-yellow-100 text-yellow-800",
    Offline: "bg-gray-100 text-gray-800",
  }

  return (
    <Card className="bg-white shadow-sm border-0">
      <CardHeader>
        <CardTitle className="text-lg">Team Performance</CardTitle>
      </CardHeader>
      <CardContent>
        <div className="overflow-x-auto">
          <table className="w-full text-sm">
            <thead>
              <tr className="border-b border-border">
                <th className="text-left py-3 px-4 font-semibold text-muted-foreground">Name</th>
                <th className="text-left py-3 px-4 font-semibold text-muted-foreground">Resolved</th>
                <th className="text-left py-3 px-4 font-semibold text-muted-foreground">Avg Time</th>
                <th className="text-left py-3 px-4 font-semibold text-muted-foreground">Rating</th>
                <th className="text-left py-3 px-4 font-semibold text-muted-foreground">KB Contributions</th>
                <th className="text-left py-3 px-4 font-semibold text-muted-foreground">Status</th>
              </tr>
            </thead>
            <tbody>
              {supervisors.length === 0 ? (
                <tr>
                  <td colSpan={6} className="py-8 px-4 text-center text-muted-foreground">
                    No supervisors found. Data will appear here when supervisors are added.
                  </td>
                </tr>
              ) : (
                supervisors.map((supervisor) => (
                  <tr key={supervisor.id} className="border-b border-border hover:bg-muted/50">
                    <td className="py-4 px-4">
                      <div className="flex items-center gap-3">
                        <div className="w-8 h-8 rounded-full bg-primary/20 flex items-center justify-center text-xs font-semibold text-primary">
                          {supervisor.avatar}
                        </div>
                        <div>
                          <p className="font-medium text-foreground">{supervisor.name}</p>
                          <p className="text-xs text-muted-foreground">{supervisor.role}</p>
                        </div>
                      </div>
                    </td>
                    <td className="py-4 px-4 text-foreground font-medium">{supervisor.resolved}</td>
                    <td className="py-4 px-4 text-foreground">{supervisor.avgTime}</td>
                    <td className="py-4 px-4">
                      <div className="flex items-center gap-1">
                        <Star className="w-4 h-4 fill-yellow-400 text-yellow-400" />
                        <span className="text-foreground font-medium">{supervisor.rating}</span>
                      </div>
                    </td>
                    <td className="py-4 px-4 text-foreground">{supervisor.kbContributions}</td>
                    <td className="py-4 px-4">
                      <Badge className={`${statusColors[supervisor.status]} border-0`} variant="secondary">
                        {supervisor.status}
                      </Badge>
                    </td>
                  </tr>
                ))
              )}
            </tbody>
          </table>
        </div>
      </CardContent>
    </Card>
  )
}

export default SupervisorTable;
