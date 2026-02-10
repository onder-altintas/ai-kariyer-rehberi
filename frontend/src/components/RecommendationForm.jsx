import React, { useState } from 'react';
import { Search, Code2, Cpu, Sparkles, Loader2 } from 'lucide-react';

const RecommendationForm = ({ onRecommend }) => {
    const [interests, setInterests] = useState('');
    const [skills, setSkills] = useState('');
    const [loading, setLoading] = useState(false);

    const handleSubmit = async (e) => {
        e.preventDefault();
        setLoading(true);

        // Virgül veya boşluk ile ayrılmış değerleri listeye çevir
        const interestList = interests.split(/[\s,]+/).filter(i => i.trim());
        const skillList = skills.split(/[\s,]+/).filter(s => s.trim());

        await onRecommend({
            interests: interestList,
            current_skills: skillList,
            goals: []
        });

        setLoading(false);
    };

    return (
        <form onSubmit={handleSubmit} className="bg-white p-8 rounded-2xl shadow-xl shadow-slate-200 border border-slate-100 relative overflow-hidden group">
            <div className="absolute top-0 left-0 w-full h-1 bg-gradient-to-r from-indigo-500 via-purple-500 to-pink-500"></div>

            <div className="mb-8 text-center">
                <h2 className="text-2xl font-bold text-slate-800 mb-2 font-display">Kariyer Profilini Oluştur</h2>
                <p className="text-slate-500 text-sm">Yapay zeka size en uygun rotayı çizsin.</p>
            </div>

            <div className="space-y-6">
                <div>
                    <label className="block text-slate-700 text-sm font-semibold mb-2 ml-1">
                        İlgi Alanların
                    </label>
                    <div className="relative">
                        <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
                            <Sparkles className="h-5 w-5 text-indigo-400" />
                        </div>
                        <input
                            type="text"
                            value={interests}
                            onChange={(e) => setInterests(e.target.value)}
                            className="block w-full pl-10 pr-3 py-3 border border-slate-200 rounded-xl leading-5 bg-slate-50 placeholder-slate-400 focus:outline-none focus:bg-white focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition-all duration-200 sm:text-sm"
                            placeholder="Örn: Yapay Zeka, Web Geliştirme, Veri Bilimi..."
                        />
                    </div>
                </div>

                <div>
                    <label className="block text-slate-700 text-sm font-semibold mb-2 ml-1">
                        Mevcut Becerilerin
                    </label>
                    <div className="relative">
                        <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
                            <Code2 className="h-5 w-5 text-emerald-500" />
                        </div>
                        <input
                            type="text"
                            value={skills}
                            onChange={(e) => setSkills(e.target.value)}
                            className="block w-full pl-10 pr-3 py-3 border border-slate-200 rounded-xl leading-5 bg-slate-50 placeholder-slate-400 focus:outline-none focus:bg-white focus:ring-2 focus:ring-emerald-500 focus:border-emerald-500 transition-all duration-200 sm:text-sm"
                            placeholder="Örn: Python, JavaScript, SQL, React..."
                        />
                    </div>
                </div>

                <button
                    type="submit"
                    disabled={loading}
                    className={`w-full flex items-center justify-center py-4 px-4 border border-transparent rounded-xl shadow-lg text-sm font-bold text-white transition-all duration-300 transform hover:-translate-y-0.5 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500 ${loading
                        ? 'bg-slate-400 cursor-not-allowed shadow-none'
                        : 'bg-gradient-to-r from-indigo-600 to-violet-600 hover:shadow-indigo-500/30'
                        }`}
                >
                    {loading ? (
                        <>
                            <Loader2 className="animate-spin -ml-1 mr-2 h-5 w-5" />
                            Analiz Ediliyor...
                        </>
                    ) : (
                        <>
                            <Search className="-ml-1 mr-2 h-5 w-5" />
                            Kariyer Yolumu Çiz
                        </>
                    )}
                </button>
            </div>
        </form>
    );
};

export default RecommendationForm;
