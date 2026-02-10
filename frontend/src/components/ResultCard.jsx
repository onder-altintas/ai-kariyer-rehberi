import React from 'react';
import { BookOpen, Award, TrendingUp, CheckCircle2 } from 'lucide-react';

const ResultCard = ({ results, type }) => {
    if (!results || results.length === 0) return null;

    const isCourse = type === 'course';
    const borderColor = isCourse ? 'border-blue-200' : 'border-emerald-200';
    const accentColor = isCourse ? 'bg-blue-50' : 'bg-emerald-50';
    const textColor = isCourse ? 'text-blue-700' : 'text-emerald-700';
    const badgeColor = isCourse ? 'bg-blue-100 text-blue-700' : 'bg-emerald-100 text-emerald-700';

    return (
        <div className="space-y-4">
            {results.map((item, index) => (
                <div
                    key={item.id}
                    className={`bg-white rounded-xl shadow-md border-2 ${borderColor} overflow-hidden hover:shadow-xl hover:scale-[1.02] transition-all duration-300 group animate-fade-in-up`}
                    style={{ animationDelay: `${index * 100}ms` }}
                >
                    {/* Top Accent Bar */}
                    <div className={`h-1.5 ${isCourse ? 'bg-gradient-to-r from-blue-500 to-cyan-500' : 'bg-gradient-to-r from-emerald-500 to-teal-500'}`}></div>

                    <div className="p-6">
                        {/* Header */}
                        <div className="flex items-start justify-between mb-4">
                            <div className="flex-1">
                                <h4 className={`font-bold text-lg mb-2 ${textColor} group-hover:text-opacity-80 transition-colors font-display`}>
                                    {item.title}
                                </h4>
                                <p className="text-slate-600 text-sm leading-relaxed line-clamp-2">
                                    {item.description}
                                </p>
                            </div>
                            <div className={`ml-4 p-2 rounded-lg ${accentColor} flex-shrink-0`}>
                                {isCourse ? (
                                    <BookOpen className={`w-5 h-5 ${textColor}`} />
                                ) : (
                                    <Award className={`w-5 h-5 ${textColor}`} />
                                )}
                            </div>
                        </div>

                        {/* Skills Section */}
                        <div className="mt-4 pt-4 border-t border-slate-100">
                            <div className="flex items-center mb-3">
                                <CheckCircle2 className="w-4 h-4 text-slate-400 mr-2" />
                                <p className="text-xs font-semibold text-slate-500 uppercase tracking-wider">
                                    {isCourse ? 'Öğrenilecek Beceriler' : 'Gereken Beceriler'}
                                </p>
                            </div>
                            <div className="flex flex-wrap gap-2">
                                {(isCourse ? item.skills_taught : item.required_skills).map((skill, skillIndex) => (
                                    <span
                                        key={skillIndex}
                                        className={`inline-flex items-center px-3 py-1 rounded-full text-xs font-medium ${badgeColor} transition-transform hover:scale-105`}
                                    >
                                        {skill}
                                    </span>
                                ))}
                            </div>
                        </div>
                    </div>
                </div>
            ))}
        </div>
    );
};

export default ResultCard;
