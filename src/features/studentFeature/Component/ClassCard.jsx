// C:\Users\nqt00\Desktop\itat-fe\src\features\studentFeature\Component\ClassCard.jsx
import React, {useState} from "react";
import {Clock, User} from "lucide-react";
import {useNavigate} from "react-router-dom";
import {apiFetch} from "../../auth/Service/authService.js";

const ClassCard = ({classInfo}) => {
    const [courses, setCourses] = useState([]);

    const navigate = useNavigate()
    const className = classInfo.Classes_?.ClassName || "Unknown Class";
    const joinedAt = classInfo.JoinedAt
        ? new Date(classInfo.JoinedAt).toLocaleDateString()
        : "N/A";
    const status = classInfo.Status === 1 ? "Active" : "Inactive";

    return (
        <div className=" bg-white rounded-xl shadow-md border border-gray-300 overflow-hidden">
            {/* Header lớp với gradient và chữ nổi */}
            <div className="p-4 bg-gradient-to-r from-blue-500 via-blue-600 to-purple-600 text-center relative">
                <h2 className="text-2xl font-bold text-yellow-300 drop-shadow-lg">
                    {className}
                </h2>
            </div>

            {/* Thông tin lớp */}
            <div className="p-4 flex flex-col gap-2">
                <div className="flex items-center gap-2">
                    <Clock className="w-4 h-4 text-gray-600"/>
                    <span>Joined: {joinedAt}</span>
                </div>
                <div className="flex items-center gap-2">
                    <User className="w-4 h-4 text-gray-600"/>
                    <span>Status: {status}</span>
                </div>
            </div>

            {/* Button Vào lớp */}
            <div className="p-4">
                <button
                    className="w-full bg-blue-600 hover:bg-blue-700 text-white font-semibold py-2 rounded-lg transition-colors"
                    onClick={async () => {
                        try {
                            const res = await apiFetch(`/student/getCourseInClass?classId=${classInfo.ClassID}`);
                            if (res.ok) {
                                const data = await res.json();
                                setCourses(data);

                                // Truyền data sang route khác qua state
                                navigate("/studentSelectCourse", {
                                    state: { courses: data, classInfo: classInfo },
                                });
                            } else {
                                console.error("Failed to fetch courses:", res.status);
                            }
                        } catch (error) {
                            console.error("Error fetching course:", error);
                        }
                    }}

                >
                    Vào lớp
                </button>

            </div>
        </div>
    );
};

export default ClassCard;
