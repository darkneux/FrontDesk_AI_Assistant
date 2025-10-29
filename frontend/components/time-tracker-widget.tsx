"use client"

import { useState, useEffect } from "react"
import { Card, CardContent } from "@/components/ui/card"
import { Play, Pause, Square } from "lucide-react"
import { Button } from "@/components/ui/button"

export function TimeTrackerWidget() {
  const [seconds, setSeconds] = useState(5048) // 01:24:08
  const [isRunning, setIsRunning] = useState(false)

  useEffect(() => {
    let interval: NodeJS.Timeout
    if (isRunning) {
      interval = setInterval(() => {
        setSeconds((s) => s + 1)
      }, 1000)
    }
    return () => clearInterval(interval)
  }, [isRunning])

  const hours = Math.floor(seconds / 3600)
  const minutes = Math.floor((seconds % 3600) / 60)
  const secs = seconds % 60

  const formatTime = (num: number) => String(num).padStart(2, "0")

  return (
    <Card className="bg-gradient-to-br from-primary/10 to-primary/5 shadow-sm border-0 fixed bottom-8 right-8 w-64">
      <CardContent className="p-6">
        <div className="text-center space-y-4">
          <p className="text-xs text-muted-foreground uppercase tracking-wide">Session Timer</p>
          <div className="text-xl font-mono font-bold text-primary">
            {formatTime(hours)}:{formatTime(minutes)}:{formatTime(secs)}
          </div>
          <div className="flex gap-2 justify-center">
            <Button size="sm" variant="outline" onClick={() => setIsRunning(!isRunning)} className="rounded-lg">
              {isRunning ? <Pause className="w-4 h-4" /> : <Play className="w-4 h-4" />}
            </Button>
            <Button size="sm" variant="outline" onClick={() => setSeconds(0)} className="rounded-lg">
              <Square className="w-4 h-4" />
            </Button>
          </div>
        </div>
      </CardContent>
    </Card>
  )
}
