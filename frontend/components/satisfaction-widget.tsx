"use client"

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from "recharts"
import { Star, ThumbsUp, ThumbsDown } from "lucide-react"

const ratingData = [
  { rating: "5★", count: 245 },
  { rating: "4★", count: 128 },
  { rating: "3★", count: 42 },
  { rating: "2★", count: 15 },
  { rating: "1★", count: 8 },
]

export function SatisfactionWidget() {
  return (
    <Card className="bg-white shadow-sm border-0">
      <CardHeader>
        <CardTitle className="text-lg">Customer Satisfaction</CardTitle>
      </CardHeader>
      <CardContent>
        <div className="space-y-6">
          {/* Average Rating */}
          <div className="flex items-center justify-between pb-6 border-b border-border">
            <div>
              <p className="text-sm text-muted-foreground mb-1">Average Rating</p>
              <div className="flex items-center gap-2">
                <span className="text-3xl font-bold text-foreground">4.6</span>
                <div className="flex gap-1">
                  {[...Array(5)].map((_, i) => (
                    <Star
                      key={i}
                      className={`w-4 h-4 ${i < 4 ? "fill-yellow-400 text-yellow-400" : "text-gray-300"}`}
                    />
                  ))}
                </div>
              </div>
            </div>
            <div className="flex gap-4">
              <div className="flex items-center gap-2 text-green-600">
                <ThumbsUp className="w-5 h-5" />
                <span className="text-sm font-medium">438</span>
              </div>
              <div className="flex items-center gap-2 text-red-600">
                <ThumbsDown className="w-5 h-5" />
                <span className="text-sm font-medium">23</span>
              </div>
            </div>
          </div>

          {/* Rating Distribution */}
          <div>
            <p className="text-sm font-semibold text-foreground mb-4">Rating Distribution</p>
            <ResponsiveContainer width="100%" height={200}>
              <BarChart data={ratingData} layout="vertical">
                <CartesianGrid strokeDasharray="3 3" stroke="#e5e7eb" />
                <XAxis type="number" />
                <YAxis dataKey="rating" type="category" width={40} />
                <Tooltip
                  contentStyle={{
                    backgroundColor: "rgba(255, 255, 255, 0.95)",
                    border: "1px solid #e5e7eb",
                    borderRadius: "8px",
                  }}
                />
                <Bar dataKey="count" fill="#7CB597" radius={4} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>
      </CardContent>
    </Card>
  )
}
