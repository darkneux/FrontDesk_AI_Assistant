"use client"

import { useState, useEffect } from "react"
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Cell } from "recharts"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { fetchHelpRequests } from "@/lib/api"

interface HelpRequest {
  id: string;
  question: string;
  caller_id: string;
  status: string;
  created_at: string;
  priority: string;
}

interface ChartData {
  day: string;
  requests: number;
}

export function HelpRequestsChart() {
  const [chartData, setChartData] = useState<ChartData[]>([]);

  useEffect(() => {
    const getChartData = async () => {
      try {
        const allRequests: HelpRequest[] = await fetchHelpRequests();

        const dailyCounts: { [key: string]: number } = {};
        const daysOfWeek = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];

        // Initialize counts for the last 7 days
        for (let i = 6; i >= 0; i--) {
          const date = new Date();
          date.setDate(date.getDate() - i);
          const dayName = daysOfWeek[date.getDay()];
          dailyCounts[dayName] = 0;
        }

        allRequests.forEach(request => {
          const requestDate = new Date(request.created_at);
          const dayName = daysOfWeek[requestDate.getDay()];
          if (dailyCounts.hasOwnProperty(dayName)) {
            dailyCounts[dayName]++;
          }
        });

        const formattedData: ChartData[] = daysOfWeek.map(day => ({
          day,
          requests: dailyCounts[day] || 0,
        }));

        setChartData(formattedData);
      } catch (error) {
        console.error("Failed to fetch help requests for chart:", error);
      }
    };

    getChartData();
  }, []);

  return (
    <Card className="bg-card border border-border">
      <CardHeader>
        <CardTitle>Help Requests This Week</CardTitle>
        <CardDescription>Daily request volume across all channels</CardDescription>
      </CardHeader>
      <CardContent>
        <ResponsiveContainer width="100%" height={300}>
          <BarChart data={chartData} margin={{ top: 20, right: 30, left: 0, bottom: 0 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="var(--color-border)" vertical={false} />
            <XAxis dataKey="day" stroke="var(--color-muted-foreground)" style={{ fontSize: "12px" }} />
            <YAxis stroke="var(--color-muted-foreground)" style={{ fontSize: "12px" }} />
            <Tooltip
              contentStyle={{
                backgroundColor: "var(--color-card)",
                border: `1px solid var(--color-border)`,
                borderRadius: "8px",
              }}
              cursor={{ fill: "rgba(0, 0, 0, 0.05)" }}
            />
            <Bar dataKey="requests" radius={[8, 8, 0, 0]} fill="var(--color-primary)">
              {chartData.map((entry, index) => (
                <Cell key={`cell-${index}`} fill="var(--color-primary)" />
              ))}
            </Bar>
          </BarChart>
        </ResponsiveContainer>
      </CardContent>
    </Card>
  )
}
