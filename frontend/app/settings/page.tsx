"use client"

import { useState, useEffect } from "react"
import { Card } from "@/components/ui/card"
import { Bell, Lock, User, Palette, Globe, Save } from "lucide-react"

export default function SettingsPage() {
  const [emailNotifications, setEmailNotifications] = useState(true)
  const [desktopNotifications, setDesktopNotifications] = useState(false)
  const [selectedSection, setSelectedSection] = useState<string | null>(null)
  const [profileData, setProfileData] = useState({
    fullName: "",
    email: "",
    phone: "",
    businessName: "",
  })

  useEffect(() => {
    if (typeof window !== "undefined") {
      const savedName = localStorage.getItem("user_name") || ""
      const savedEmail = localStorage.getItem("user_email") || ""
      setProfileData(prev => ({
        ...prev,
        fullName: savedName,
        email: savedEmail,
      }))
    }
  }, [])
  const settingsSections = [
    {
      id: "profile",
      title: "Profile Settings",
      icon: User,
      description: "Manage your personal information and preferences",
    },
    {
      id: "notifications",
      title: "Notifications",
      icon: Bell,
      description: "Configure how you receive alerts and updates",
    },
    {
      id: "security",
      title: "Security & Privacy",
      icon: Lock,
      description: "Manage your password and security settings",
    },
    {
      id: "appearance",
      title: "Appearance",
      icon: Palette,
      description: "Customize the look and feel of your dashboard",
    },
    {
      id: "language",
      title: "Language & Region",
      icon: Globe,
      description: "Set your preferred language and timezone",
    },
  ]

  const handleSectionClick = (sectionId: string) => {
    setSelectedSection(sectionId)
  }

  const handleSaveSettings = () => {
    // TODO: Implement actual API call to save settings
    alert(`Settings saved!\n\nEmail Notifications: ${emailNotifications}\nDesktop Notifications: ${desktopNotifications}`)
  }

  const handleSaveProfile = () => {
    // TODO: Implement actual API call to save profile
    alert(`Profile updated:\n\nName: ${profileData.fullName}\nEmail: ${profileData.email}\nPhone: ${profileData.phone}\nBusiness: ${profileData.businessName}`)
    setSelectedSection(null)
  }

  const handleProfileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setProfileData({
      ...profileData,
      [e.target.name]: e.target.value,
    })
  }

  return (
    <div className="p-8 space-y-8">
      <div className="space-y-6">

        <div className="grid gap-6 md:grid-cols-2">
          {settingsSections.map((section) => {
            const Icon = section.icon
            return (
              <Card
                key={section.id}
                onClick={() => handleSectionClick(section.id)}
                className="p-6 hover:shadow-lg transition-shadow cursor-pointer group"
              >
                <div className="flex items-start gap-4">
                  <div className="w-12 h-12 rounded-lg bg-primary/10 flex items-center justify-center group-hover:bg-primary/20 transition-colors">
                    <Icon className="w-6 h-6 text-primary" />
                  </div>
                  <div className="flex-1">
                    <h3 className="font-semibold text-lg mb-1">{section.title}</h3>
                    <p className="text-sm text-muted-foreground">{section.description}</p>
                  </div>
                </div>
              </Card>
            )
          })}
        </div>

        <Card className="p-6">
          <h3 className="font-semibold text-lg mb-4">Quick Settings</h3>
          <div className="space-y-4">
            <div className="flex items-center justify-between">
              <div>
                <p className="font-medium">Email Notifications</p>
                <p className="text-sm text-muted-foreground">Receive email updates for new help requests</p>
              </div>
              <label className="relative inline-flex items-center cursor-pointer">
                <input
                  type="checkbox"
                  className="sr-only peer"
                  checked={emailNotifications}
                  onChange={(e) => setEmailNotifications(e.target.checked)}
                />
                <div className="w-11 h-6 bg-gray-200 peer-focus:outline-none peer-focus:ring-4 peer-focus:ring-primary/20 rounded-full peer peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-primary"></div>
              </label>
            </div>

            <div className="flex items-center justify-between">
              <div>
                <p className="font-medium">Desktop Notifications</p>
                <p className="text-sm text-muted-foreground">Show desktop alerts for urgent requests</p>
              </div>
              <label className="relative inline-flex items-center cursor-pointer">
                <input
                  type="checkbox"
                  className="sr-only peer"
                  checked={desktopNotifications}
                  onChange={(e) => setDesktopNotifications(e.target.checked)}
                />
                <div className="w-11 h-6 bg-gray-200 peer-focus:outline-none peer-focus:ring-4 peer-focus:ring-primary/20 rounded-full peer peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-primary"></div>
              </label>
            </div>
          </div>

          <div className="pt-4 border-t flex justify-end">
            <button
              onClick={handleSaveSettings}
              className="px-4 py-2 bg-primary text-primary-foreground rounded-lg hover:bg-primary/90 transition-colors flex items-center gap-2"
            >
              <Save className="w-4 h-4" />
              Save Preferences
            </button>
          </div>
        </Card>
      </div>

      {/* Profile Settings Modal */}
      {selectedSection === "profile" && (
        <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50 p-4">
          <Card className="w-full max-w-md p-6 space-y-4">
            <h3 className="text-xl font-semibold">Profile Settings</h3>

            <div className="space-y-4">
              <div className="space-y-2">
                <label className="text-sm font-medium">Full Name</label>
                <input
                  name="fullName"
                  type="text"
                  value={profileData.fullName}
                  onChange={handleProfileChange}
                  className="w-full px-4 py-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-primary"
                />
              </div>

              <div className="space-y-2">
                <label className="text-sm font-medium">Email</label>
                <input
                  name="email"
                  type="email"
                  value={profileData.email}
                  onChange={handleProfileChange}
                  className="w-full px-4 py-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-primary"
                />
              </div>

              <div className="space-y-2">
                <label className="text-sm font-medium">Phone</label>
                <input
                  name="phone"
                  type="tel"
                  value={profileData.phone}
                  onChange={handleProfileChange}
                  className="w-full px-4 py-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-primary"
                />
              </div>

              <div className="space-y-2">
                <label className="text-sm font-medium">Business Name</label>
                <input
                  name="businessName"
                  type="text"
                  value={profileData.businessName}
                  onChange={handleProfileChange}
                  className="w-full px-4 py-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-primary"
                />
              </div>
            </div>

            <div className="flex gap-3 justify-end">
              <button
                onClick={() => setSelectedSection(null)}
                className="px-4 py-2 border rounded-lg hover:bg-secondary transition-colors"
              >
                Cancel
              </button>
              <button
                onClick={handleSaveProfile}
                className="px-4 py-2 bg-primary text-primary-foreground rounded-lg hover:bg-primary/90 transition-colors flex items-center gap-2"
              >
                <Save className="w-4 h-4" />
                Save Changes
              </button>
            </div>
          </Card>
        </div>
      )}

      {/* Other Settings Modals */}
      {selectedSection && selectedSection !== "profile" && (
        <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50 p-4">
          <Card className="w-full max-w-md p-6 space-y-4">
            <h3 className="text-xl font-semibold">
              {settingsSections.find((s) => s.id === selectedSection)?.title}
            </h3>
            <p className="text-muted-foreground">
              This section is under development. Settings will be available soon.
            </p>
            <div className="flex justify-end">
              <button
                onClick={() => setSelectedSection(null)}
                className="px-4 py-2 bg-primary text-primary-foreground rounded-lg hover:bg-primary/90 transition-colors"
              >
                Close
              </button>
            </div>
          </Card>
        </div>
      )}
    </div>
  )
}
