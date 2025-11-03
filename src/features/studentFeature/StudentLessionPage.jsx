import { useLocation } from "react-router-dom";
import { useState } from "react";
import LessonList from "./Component/LessionList.jsx";
import LessonContent from "./Component/LessonContent.jsx";


export default function StudentLessionPage() {
    const location = useLocation();
    const { courseID } = location.state || {};
    const [selectedLesson, setSelectedLesson] = useState(null);

    return (
        <div className="flex h-screen">
            <LessonList courseID={courseID} onSelectLesson={setSelectedLesson} />
            <LessonContent selectedLesson={selectedLesson} />
        </div>
    );
}
