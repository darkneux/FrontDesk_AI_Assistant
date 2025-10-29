"use client"

import { useState, useEffect } from "react"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { PieChart, Pie, Cell, ResponsiveContainer, Legend, Tooltip } from "recharts"
import { fetchTotalKnowledgeBaseArticlesCount, fetchLearnedKnowledgeBaseArticlesCount } from "@/lib/api"

const COLORS = ["#7CB597", "#E5B25D"]

export function KBGrowthChart() {
  const [chartData, setChartData] = useState<{ name: string; value: number }[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const getKBData = async () => {
      setLoading(true);
      
      if (typeof window === "undefined") {
        setChartData([
          { name: "Manual Entries", value: 0 },
          { name: "Learned Entries", value: 0 },
        ]);
        setLoading(false);
        return;
      }

      const token = localStorage.getItem("auth_token");
      if (!token) {
        setChartData([
          { name: "Manual Entries", value: 0 },
          { name: "Learned Entries", value: 0 },
        ]);
        setLoading(false);
        return;
      }

      try {
        const total = await fetchTotalKnowledgeBaseArticlesCount();
        const learned = await fetchLearnedKnowledgeBaseArticlesCount();
        const manual = Math.max(0, total - learned);

        setChartData([
          { name: "Manual Entries", value: manual },
          { name: "Learned Entries", value: learned },
        ]);
      } catch (error: any) {
        console.error("Failed to fetch KB growth data:", error?.message || error);
        setChartData([
          { name: "Manual Entries", value: 0 },
          { name: "Learned Entries", value: 0 },
        ]);
      } finally {
        setLoading(false);
      }
    };
    
    const timer = setTimeout(() => {
      getKBData();
    }, 500);
    
    return () => clearTimeout(timer);
  }, []);

  return (
    <Card className="bg-white shadow-sm border-0">
      <CardHeader>
        <CardTitle className="text-lg">Knowledge Base Growth</CardTitle>
      </CardHeader>
      <CardContent>
        <div className="h-64 flex items-center justify-center">
          {loading ? (
            <div className="text-muted-foreground">Loading chart data...</div>
          ) : chartData.length > 0 && chartData.some(d => d.value > 0) ? (
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie data={chartData} cx="50%" cy="50%" innerRadius={60} outerRadius={100} paddingAngle={2} dataKey="value">
                  {chartData.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                  ))}
                </Pie>
                <Tooltip
                  formatter={(value) => `${value}`}
                  contentStyle={{
                    backgroundColor: "rgba(255, 255, 255, 0.95)",
                    border: "1px solid #e5e7eb",
                    borderRadius: "8px",
                  }}
                />
                <Legend />
              </PieChart>
            </ResponsiveContainer>
          ) : (
            <div className="text-muted-foreground text-sm">No knowledge base entries yet</div>
          )}
        </div>
      </CardContent>
    </Card>
  )
}
