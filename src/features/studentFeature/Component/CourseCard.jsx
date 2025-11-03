// C:\Users\nqt00\Desktop\itat-fe\src\features\studentFeature\Component\CourseCard.jsx
import React from "react";
import { BookOpen, Calendar, Star } from "lucide-react";

const CourseCard = ({ courseInfo, onSelect }) => {
    const courseName = courseInfo.Courses_?.CourseName || "Unknown Course";
    const description =
        courseInfo.Courses_?.Description || "Không có mô tả cho khóa học này.";
    const assignedAt = courseInfo.AssignedAt
        ? new Date(courseInfo.AssignedAt).toLocaleDateString()
        : "N/A";

    return (
        <div
            onClick={() => onSelect?.(courseInfo)}
            className="relative bg-gradient-to-br from-indigo-500 via-purple-500 to-pink-500
                 rounded-xl shadow-md text-white overflow-hidden
                 transform hover:scale-105 transition-transform duration-300 cursor-pointer
                 w-full h-40 hover:shadow-[0_0_20px_rgba(147,51,234,0.6)]"
        >
            {/* overlay mờ tạo chiều sâu */}
            <div className="absolute inset-0 bg-black/25"></div>

            <div className="relative p-3 flex flex-col justify-between h-full z-10">
                <div>
                    <div className="flex items-center gap-2">
                        <BookOpen className="w-4 h-4 text-yellow-300" />
                        <h2 className="text-lg font-bold drop-shadow-sm line-clamp-1">
                            {courseName}
                        </h2>
                    </div>
                    <p className="text-xs text-gray-100 line-clamp-2 mt-1">{description}</p>
                </div>

                <div className="flex items-center justify-between text-xs mt-1">
                    <div className="flex items-center gap-1">
                        <Calendar className="w-3 h-3 text-yellow-200" />
                        <span>{assignedAt}</span>
                    </div>
                    <div className="flex items-center gap-1">
                        <Star className="w-3 h-3 text-yellow-300 fill-yellow-300" />
                        <span>5.0</span>
                    </div>
                </div>

                <button
                    className="mt-2 bg-white/90 text-indigo-700 text-xs font-semibold py-1 rounded-md
                     hover:bg-yellow-300 hover:text-indigo-800 transition"
                >
                    Xem chi tiết
                </button>
            </div>
        </div>
    );
};

export default CourseCard;
