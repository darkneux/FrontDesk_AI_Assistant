"use client"

import { useState, useEffect } from "react"
import { Card } from "./ui/card"
import { Clock } from "lucide-react"
import { fetchResponseTimeBreakdown } from "@/lib/api"

export function ResolutionTimeWidget() {
  const [responseTimeData, setResponseTimeData] = useState([
    { range: "0-5min", count: 0, color: "bg-green-500", percentage: 0 },
    { range: "5-15min", count: 0, color: "bg-blue-500", percentage: 0 },
    { range: "15-30min", count: 0, color: "bg-yellow-500", percentage: 0 },
    { range: "30min+", count: 0, color: "bg-red-500", percentage: 0 },
  ])

  useEffect(() => {
    const fetchData = async () => {
      const token = typeof window !== "undefined" ? localStorage.getItem("auth_token") : null;
      if (!token) {
        console.warn("No auth token found for analytics request");
        return;
      }

      try {
        const data = await fetchResponseTimeBreakdown()
        
        const ranges = [
          { key: "0-5min", color: "bg-green-500" },
          { key: "5-15min", color: "bg-blue-500" },
          { key: "15-30min", color: "bg-yellow-500" },
          { key: "30min+", color: "bg-red-500" },
        ]
        
        const total = Object.values(data).reduce((sum: number, count: number) => sum + count, 0)
        
        const formattedData = ranges.map(range => {
          const count = data[range.key] || 0
          const percentage = total > 0 ? Math.round((count / total) * 100) : 0
          
          return {
            range: range.key.replace("min", "m"),
            count,
            color: range.color,
            percentage
          }
        })
        
        setResponseTimeData(formattedData)
      } catch (error: any) {
        // Errors are already handled in fetchResponseTimeBreakdown
        // Component will display zeros, which is the expected behavior
        // when backend is unavailable or no data exists
      }
    }
    
    // Remove delay - fetch immediately
    fetchData()
  }, [])

  const totalRequests = responseTimeData.reduce((sum, item) => sum + item.count, 0)

  return (
    <Card className="p-6">
      <div className="space-y-6">
        <div className="flex items-center justify-between">
          <h3 className="text-lg font-semibold">Response Time Breakdown</h3>
          <div className="p-2 rounded-lg bg-primary/10">
            <Clock className="w-5 h-5 text-primary" />
          </div>
        </div>

        <div className="space-y-4">
          {responseTimeData.map((item) => (
            <div key={item.range} className="space-y-2">
              <div className="flex items-center justify-between text-sm">
                <span className="font-medium">{item.range}</span>
                <div className="flex items-center gap-3">
                  <span className="text-muted-foreground">{item.count} requests</span>
                  <span className="font-semibold">{item.percentage}%</span>
                </div>
              </div>
              <div className="relative h-2 bg-secondary rounded-full overflow-hidden">
                <div
                  className={`absolute left-0 top-0 h-full ${item.color} transition-all duration-500`}
                  style={{ width: `${item.percentage}%` }}
                />
              </div>
            </div>
          ))}
        </div>

        <div className="pt-4 border-t">
          <div className="flex items-center justify-between">
            <span className="text-sm text-muted-foreground">Total Requests</span>
            <span className="text-2xl font-bold text-primary">{totalRequests}</span>
          </div>
          <div className="mt-2 flex items-center justify-between">
            <span className="text-sm text-muted-foreground">Average Response Time</span>
            <span className="text-lg font-semibold">
              {totalRequests > 0 
                ? ((responseTimeData[0].count * 2.5 + responseTimeData[1].count * 10 + responseTimeData[2].count * 22.5 + responseTimeData[3].count * 45) / totalRequests).toFixed(1)
                : 0
              } min
            </span>
          </div>
        </div>
      </div>
    </Card>
  )
}
