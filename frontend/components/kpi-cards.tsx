"use client"

import { useState, useEffect } from "react"
import { TrendingUp, TrendingDown } from "lucide-react"
import { fetchTotalHelpRequestsCount, fetchResolvedHelpRequestsCount, fetchPendingHelpRequestsCount, fetchResponseTimeBreakdown } from "@/lib/api"

interface KPICardProps {
  label: string
  value: number
  trend: number
  trendDirection: "up" | "down"
  color: "green" | "yellow" | "red"
}

function KPICard({ label, value, trend, trendDirection, color }: KPICardProps) {
  const colorClasses = {
    green: "bg-green-50 text-green-700",
    yellow: "bg-yellow-50 text-yellow-700",
    red: "bg-red-50 text-red-700",
  }

  const trendColorClasses = {
    green: "text-green-600",
    yellow: "text-yellow-600",
    red: "text-red-600",
  }

  return (
    <div className="bg-card border border-border rounded-lg p-6 flex flex-col gap-4">
      <div className="flex items-start justify-between">
        <div>
          <p className="text-sm text-muted-foreground font-medium">{label}</p>
          <p className="text-4xl font-bold text-foreground mt-2">
            {label === "Avg Resolution Time" ? value.toFixed(1) : value.toLocaleString()}
          </p>
        </div>
        <div className={`p-2 rounded-lg ${colorClasses[color]}`}>
          {trendDirection === "up" ? <TrendingUp className="w-5 h-5" /> : <TrendingDown className="w-5 h-5" />}
        </div>
      </div>
      <div className={`text-sm font-medium ${trendColorClasses[color]}`}>
        {trendDirection === "up" ? "+" : "-"}
        {Math.abs(trend)}% from last week
      </div>
    </div>
  )
}

export function KPICards() {
  const [totalRequests, setTotalRequests] = useState(0);
  const [resolvedRequests, setResolvedRequests] = useState(0);
  const [pendingRequests, setPendingRequests] = useState(0);
  const [avgResolutionTime, setAvgResolutionTime] = useState(0);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const total = await fetchTotalHelpRequestsCount();
        setTotalRequests(total);
        const resolved = await fetchResolvedHelpRequestsCount();
        setResolvedRequests(resolved);
        const pending = await fetchPendingHelpRequestsCount();
        setPendingRequests(pending);

        const breakdown = await fetchResponseTimeBreakdown();
        
        const totalResolved = (breakdown["0-5min"] || 0) + (breakdown["5-15min"] || 0) + 
                              (breakdown["15-30min"] || 0) + (breakdown["30min+"] || 0);
        
        if (totalResolved > 0) {
          const avgTime = (
            (breakdown["0-5min"] || 0) * 2.5 +
            (breakdown["5-15min"] || 0) * 10 +
            (breakdown["15-30min"] || 0) * 22.5 +
            (breakdown["30min+"] || 0) * 45
          ) / totalResolved;
          setAvgResolutionTime(avgTime);
        } else {
          // Set to 0 if no resolved requests or backend unavailable
          setAvgResolutionTime(0);
        }
      } catch (error) {
        // Errors are handled gracefully - components will show zeros
        // when backend is unavailable or no data exists
        // Only log non-network errors
        if (error instanceof Error && !(error as any).isNetworkError) {
          console.error("Failed to fetch KPI data:", error);
        }
      }
    };
    fetchData();
  }, []);

  const kpis = [
    { label: "Total Help Requests", value: totalRequests, trend: 12, trendDirection: "up" as const, color: "green" as const },
    { label: "Resolved", value: resolvedRequests, trend: 8, trendDirection: "up" as const, color: "green" as const },
    { label: "Pending", value: pendingRequests, trend: 5, trendDirection: "down" as const, color: "yellow" as const },
    { label: "Avg Resolution Time", value: avgResolutionTime, trend: 3, trendDirection: "down" as const, color: "green" as const },
  ]

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
      {kpis.map((kpi, index) => (
        <KPICard key={index} {...kpi} />
      ))}
    </div>
  )
}
