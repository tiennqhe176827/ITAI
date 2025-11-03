// C:\Users\nqt00\Desktop\itat-fe\src\features\studentFeature\StudentDashboard.jsx
import {useEffect, useState} from "react";
import {getStudentClass} from "./services/StudentService.js";
import ClassCard from "./Component/ClassCard.jsx";
import Header from "./Component/Header.jsx";
import Footer from "./Component/Footer.jsx";

export default function StudentDashboard() {
    const [classes, setClasses] = useState([]);

    useEffect(() => {
        async function fetchClasses() {
            try {
                const data = await getStudentClass();
                setClasses(data);
            } catch (error) {
                console.error("Failed to load classes:", error);
            }
        }

        fetchClasses();
    }, []);

    return (

        <div>
            <Header/>
            <main className="flex-1 pt-24 pb-10 px-6">
                <div className="max-w-7xl mx-auto grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
                    {classes.length > 0 ? (
                        classes.map((cls) => (
                            <ClassCard key={cls.Classes_.ClassID} classInfo={cls}/>
                        ))
                    ) : (
                        <p className="text-center text-gray-500 col-span-full mt-10">
                            Không có lớp học nào.
                        </p>
                    )}
                </div>
            </main>
            <Footer/>
        </div>
    );
}