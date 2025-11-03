import './App.css'
import {BrowserRouter as Router, Routes, Route} from "react-router-dom";
import LoginPage from "./features/auth/LoginPage.jsx";
import Admindashboard from "./features/AdminFeature/AdminDashboard.jsx";
import StudentDashboard from "./features/studentFeature/StudentDashboard.jsx";
import TeacherDashboard from "./features/teacherFeature/TeacherDashboard.jsx";
import SelectCourseScreen from "./features/studentFeature/SelectCourseScreen.jsx";
import LessionList from "./features/studentFeature/Component/LessionList.jsx";
import StudentLessonPage from "./features/studentFeature/StudentLessionPage.jsx";
import PractiseLession from "./features/studentFeature/PractiseLession.jsx";

function App() {


    return (
        <Router>
            <Routes>
                <Route path="/" element={<LoginPage/>}/>
                <Route path="/adminDashBoard" element={<Admindashboard/>}/>
                <Route path="/studentDashboard" element={<StudentDashboard/>}/>
                <Route path="/teacherDashboard" element={<TeacherDashboard/>}/>
                <Route path="/studentSelectCourse" element={<SelectCourseScreen/>}/>
                <Route path="/lessionList" element={<StudentLessonPage/>}/>
                <Route path="/pratiseLession" element={<PractiseLession/>}/>
            </Routes>
        </Router>
    )
}

export default App
