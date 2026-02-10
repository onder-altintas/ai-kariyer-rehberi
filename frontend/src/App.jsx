import { useState } from 'react'
import RecommendationForm from './components/RecommendationForm'
import ResultCard from './components/ResultCard'
import axios from 'axios'
import { BrainCircuit, GraduationCap, Briefcase, AlertCircle } from 'lucide-react'
import './App.css'

function App() {
  const [recommendations, setRecommendations] = useState(null)
  const [error, setError] = useState(null)
  const [hasSearched, setHasSearched] = useState(false)

  const handleRecommend = async (userData) => {
    setError(null)
    setRecommendations(null)
    setHasSearched(true)
    try {
      const apiBaseUrl = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';
      const response = await axios.post(`${apiBaseUrl}/recommend/`, userData)
      setRecommendations(response.data)
    } catch (err) {
      console.error("Öneri hatası:", err)
      setError("Öneriler alınırken bir hata oluştu. Backend'in çalıştığından emin olun.")
    }
  }

  return (
    <div className="min-h-screen flex flex-col bg-slate-50 font-sans">
      {/* Header */}
      <header className="bg-white shadow-sm border-b border-slate-200 sticky top-0 z-10 backdrop-blur-md bg-white/90">
        <div className="container mx-auto px-4 sm:px-6 py-3 sm:py-4 flex items-center justify-between">
          <div className="flex items-center space-x-2 group cursor-pointer hover:opacity-80 transition-opacity">
            <div className="bg-indigo-600 p-1.5 sm:p-2 rounded-lg group-hover:bg-indigo-700 transition-colors">
              <BrainCircuit className="text-white w-5 h-5 sm:w-6 sm:h-6" />
            </div>
            <span className="text-lg sm:text-xl font-bold text-slate-800 tracking-tight font-display">AI Kariyer Rehberi</span>
          </div>
          <nav>
            <a href="#" className="text-xs sm:text-sm font-medium text-slate-500 hover:text-indigo-600 transition-colors">Hakkında</a>
          </nav>
        </div>
      </header>

      {/* Main Content */}
      <main className="flex-grow container mx-auto px-4 py-12 max-w-6xl">

        {/* Hero Section */}
        <div className={`text-center transition-all duration-700 ${hasSearched ? 'mb-8' : 'mb-16 mt-10'}`}>
          <h1 className="text-4xl md:text-5xl font-extrabold text-slate-900 mb-6 font-display tracking-tight leading-tight">
            Yapay Zeka ile <span className="text-transparent bg-clip-text bg-gradient-to-r from-indigo-600 to-violet-600">Geleceğini Şekillendir</span>
          </h1>
          <p className="text-lg text-slate-600 max-w-2xl mx-auto leading-relaxed">
            İlgi alanlarınıza ve becerilerinize göre size en uygun DİGEM kurslarını ve kariyer yollarını saniyeler içinde keşfedin.
          </p>
        </div>

        {/* Form Container */}
        <div className={`max-w-2xl mx-auto transition-all duration-500 ${hasSearched ? 'mb-8' : 'mb-20'}`}>
          <RecommendationForm onRecommend={handleRecommend} />
        </div>

        {/* Error Message */}
        {error && (
          <div className="max-w-2xl mx-auto mb-6 sm:mb-8 animate-fade-in">
            <div className="bg-red-50 border-l-4 border-red-500 p-3 sm:p-4 rounded-r-lg shadow-sm flex items-start">
              <AlertCircle className="text-red-500 w-4 h-4 sm:w-5 sm:h-5 mt-0.5 mr-2 sm:mr-3 flex-shrink-0" />
              <div>
                <h3 className="text-xs sm:text-sm font-bold text-red-800">Bir Hata Oluştu</h3>
                <p className="text-xs sm:text-sm text-red-700 mt-1">{error}</p>
              </div>
            </div>
          </div>
        )}

        {/* Results Section */}
        {recommendations && (
          <div className="space-y-12 animate-fade-in-up">

            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 sm:gap-8">
              {/* Courses Column */}
              <div>
                <div className="flex items-center space-x-2 sm:space-x-3 mb-4 sm:mb-6">
                  <div className="bg-blue-100 p-1.5 sm:p-2 rounded-full">
                    <GraduationCap className="w-5 h-5 sm:w-6 sm:h-6 text-blue-600" />
                  </div>
                  <h2 className="text-xl sm:text-2xl font-bold text-slate-800 font-display">Önerilen Kurslar</h2>
                </div>
                <ResultCard
                  results={recommendations.recommended_courses}
                  type="course"
                />
              </div>

              {/* Professions Column */}
              <div>
                <div className="flex items-center space-x-2 sm:space-x-3 mb-4 sm:mb-6">
                  <div className="bg-emerald-100 p-1.5 sm:p-2 rounded-full">
                    <Briefcase className="w-5 h-5 sm:w-6 sm:h-6 text-emerald-600" />
                  </div>
                  <h2 className="text-xl sm:text-2xl font-bold text-slate-800 font-display">Uygun Meslekler</h2>
                </div>
                <ResultCard
                  results={recommendations.recommended_professions}
                  type="profession"
                />
              </div>
            </div>

          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="bg-white border-t border-slate-200 py-6 sm:py-8 mt-8 sm:mt-12">
        <div className="container mx-auto px-4 text-center">
          <p className="text-slate-500 text-xs sm:text-sm">
            © 2024 AI Kariyer Rehberi. Tüm hakları saklıdır.
          </p>
        </div>
      </footer>
    </div>
  )
}

export default App
