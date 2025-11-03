// C:\Users\nqt00\Desktop\itat-fe\src\features\studentFeature\StudentSelectCourse.jsx
import React from "react";
import {useLocation, useNavigate} from "react-router-dom";
import CourseCard from "./Component/CourseCard";
import Header from "./Component/Header.jsx";
import Footer from "./Component/Footer.jsx";


function StudentSelectCourse() {
    //chú ý:đây là dòng để nhận dữ liệu
    const location = useLocation();
    const {courses} = location.state || {};

    const navigate = useNavigate();


    const handleSelectCourse = (course) => {
        console.log("Chọn khóa học:", course);
        navigate("/lessionList",
            {state: {courseID: course.Courses_.CourseID}}
            );
    };

    return (
        <div className="flex flex-col min-h-screen bg-gray-100">
            {/* Header */}
            <Header/>

            {/* Nội dung chính */}
            <main className="flex-grow p-6">
                <h1 className="text-3xl font-bold text-gray-700 mb-6">
                    Khóa học của bạn
                </h1>

                <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-4 gap-4 justify-start">
                    {courses?.length > 0 ? (
                        courses.map((c, idx) => (
                            <CourseCard
                                key={idx}
                                courseInfo={c}
                                onSelect={handleSelectCourse}
                            />
                        ))
                    ) : (
                        <p className="text-gray-500 col-span-4">Không có khóa học nào.</p>
                    )}
                </div>
            </main>

            {/* Footer */}
            <Footer/>
        </div>
    );
}

export default StudentSelectCourse;
