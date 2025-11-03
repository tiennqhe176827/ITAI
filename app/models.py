# models.py file
from typing import Optional
import datetime
import decimal

from sqlalchemy import Boolean, DECIMAL, DateTime, ForeignKeyConstraint, Identity, Index, Integer, LargeBinary, PrimaryKeyConstraint, Unicode, text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

class Base(DeclarativeBase):
    pass


class Classes(Base):
    __tablename__ = 'Classes'
    __table_args__ = (
        PrimaryKeyConstraint('ClassID', name='PK__Classes__CB1927A059C1D6D1'),
    )

    ClassID: Mapped[int] = mapped_column(Integer, Identity(start=1, increment=1), primary_key=True)
    ClassName: Mapped[str] = mapped_column(Unicode(100, 'SQL_Latin1_General_CP1_CI_AS'), nullable=False)
    CreatedAt: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime, server_default=text('(getdate())'))

    ClassCourses: Mapped[list['ClassCourses']] = relationship('ClassCourses', back_populates='Classes_')
    ClassCodingQuestions: Mapped[list['ClassCodingQuestions']] = relationship('ClassCodingQuestions', back_populates='Classes_')
    ClassEssayQuestions: Mapped[list['ClassEssayQuestions']] = relationship('ClassEssayQuestions', back_populates='Classes_')
    ClassQuizQuestions: Mapped[list['ClassQuizQuestions']] = relationship('ClassQuizQuestions', back_populates='Classes_')
    ClassStudents: Mapped[list['ClassStudents']] = relationship('ClassStudents', back_populates='Classes_')
    ClassTeachers: Mapped[list['ClassTeachers']] = relationship('ClassTeachers', back_populates='Classes_')
    ClassCodingSubmissions: Mapped[list['ClassCodingSubmissions']] = relationship('ClassCodingSubmissions', back_populates='Classes_')
    ClassEssaySubmissions: Mapped[list['ClassEssaySubmissions']] = relationship('ClassEssaySubmissions', back_populates='Classes_')
    StudentProgress: Mapped[list['StudentProgress']] = relationship('StudentProgress', back_populates='Classes_')
    ClassQuizSubmissions: Mapped[list['ClassQuizSubmissions']] = relationship('ClassQuizSubmissions', back_populates='Classes_')
    CodingSubmissions: Mapped[list['CodingSubmissions']] = relationship('CodingSubmissions', back_populates='Classes_')
    EssaySubmissions: Mapped[list['EssaySubmissions']] = relationship('EssaySubmissions', back_populates='Classes_')
    QuizSubmissions: Mapped[list['QuizSubmissions']] = relationship('QuizSubmissions', back_populates='Classes_')


class ContentBlockTypes(Base):
    __tablename__ = 'ContentBlockTypes'
    __table_args__ = (
        PrimaryKeyConstraint('BlockTypeID', name='PK__ContentB__7FF4D09ECC491FEE'),
    )

    BlockTypeID: Mapped[int] = mapped_column(Integer, Identity(start=1, increment=1), primary_key=True)
    TypeName: Mapped[str] = mapped_column(Unicode(100, 'SQL_Latin1_General_CP1_CI_AS'), nullable=False)
    Description: Mapped[Optional[str]] = mapped_column(Unicode(255, 'SQL_Latin1_General_CP1_CI_AS'))

    LessonContents: Mapped[list['LessonContents']] = relationship('LessonContents', back_populates='ContentBlockTypes_')


class Courses(Base):
    __tablename__ = 'Courses'
    __table_args__ = (
        PrimaryKeyConstraint('CourseID', name='PK__Courses__C92D71876EA2F4C1'),
    )

    CourseID: Mapped[int] = mapped_column(Integer, Identity(start=1, increment=1), primary_key=True)
    CourseName: Mapped[str] = mapped_column(Unicode(200, 'SQL_Latin1_General_CP1_CI_AS'), nullable=False)
    Description: Mapped[Optional[str]] = mapped_column(Unicode(collation='SQL_Latin1_General_CP1_CI_AS'))
    CreatedAt: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime, server_default=text('(getdate())'))

    Chapters: Mapped[list['Chapters']] = relationship('Chapters', back_populates='Courses_')
    ClassCourses: Mapped[list['ClassCourses']] = relationship('ClassCourses', back_populates='Courses_')
    Lessons: Mapped[list['Lessons']] = relationship('Lessons', back_populates='Courses_')


class Roles(Base):
    __tablename__ = 'Roles'
    __table_args__ = (
        PrimaryKeyConstraint('RoleID', name='PK__Roles__8AFACE3A9A263910'),
    )

    RoleID: Mapped[int] = mapped_column(Integer, Identity(start=1, increment=1), primary_key=True)
    RoleName: Mapped[str] = mapped_column(Unicode(100, 'SQL_Latin1_General_CP1_CI_AS'), nullable=False)

    Accounts: Mapped[list['Accounts']] = relationship('Accounts', back_populates='Roles_')


class Sysdiagrams(Base):
    __tablename__ = 'sysdiagrams'
    __table_args__ = (
        PrimaryKeyConstraint('diagram_id', name='PK__sysdiagr__C2B05B61C0B86CCC'),
        Index('UK_principal_name', 'principal_id', 'name', unique=True)
    )

    name: Mapped[str] = mapped_column(Unicode(128, 'SQL_Latin1_General_CP1_CI_AS'), nullable=False)
    principal_id: Mapped[int] = mapped_column(Integer, nullable=False)
    diagram_id: Mapped[int] = mapped_column(Integer, Identity(start=1, increment=1), primary_key=True)
    version: Mapped[Optional[int]] = mapped_column(Integer)
    definition: Mapped[Optional[bytes]] = mapped_column(LargeBinary)


class Accounts(Base):
    __tablename__ = 'Accounts'
    __table_args__ = (
        ForeignKeyConstraint(['RoleID'], ['Roles.RoleID'], name='FK__Accounts__RoleID__3C69FB99'),
        PrimaryKeyConstraint('AccountID', name='PK__Accounts__349DA586D259E55A'),
        Index('UQ__Accounts__536C85E48D777FB3', 'Username', unique=True),
        Index('UQ__Accounts__A9D10534D1A5BC43', 'Email', unique=True),
        Index('unique_username', 'Username', unique=True)
    )

    AccountID: Mapped[int] = mapped_column(Integer, Identity(start=1, increment=1), primary_key=True)
    Username: Mapped[str] = mapped_column(Unicode(50, 'SQL_Latin1_General_CP1_CI_AS'), nullable=False)
    PasswordHash: Mapped[str] = mapped_column(Unicode(255, 'SQL_Latin1_General_CP1_CI_AS'), nullable=False)
    RoleID: Mapped[int] = mapped_column(Integer, nullable=False)
    Email: Mapped[Optional[str]] = mapped_column(Unicode(100, 'SQL_Latin1_General_CP1_CI_AS'))
    CreatedAt: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime, server_default=text('(getdate())'))
    FullName: Mapped[Optional[str]] = mapped_column(Unicode(255, 'SQL_Latin1_General_CP1_CI_AS'))

    Roles_: Mapped['Roles'] = relationship('Roles', back_populates='Accounts')
    ClassCodingQuestions: Mapped[list['ClassCodingQuestions']] = relationship('ClassCodingQuestions', back_populates='Accounts_')
    ClassEssayQuestions: Mapped[list['ClassEssayQuestions']] = relationship('ClassEssayQuestions', back_populates='Accounts_')
    ClassQuizQuestions: Mapped[list['ClassQuizQuestions']] = relationship('ClassQuizQuestions', back_populates='Accounts_')
    ClassStudents: Mapped[list['ClassStudents']] = relationship('ClassStudents', back_populates='Accounts_')
    ClassTeachers: Mapped[list['ClassTeachers']] = relationship('ClassTeachers', back_populates='Accounts_')
    ClassCodingSubmissions: Mapped[list['ClassCodingSubmissions']] = relationship('ClassCodingSubmissions', foreign_keys='[ClassCodingSubmissions.GradedBy]', back_populates='Accounts_')
    ClassCodingSubmissions_: Mapped[list['ClassCodingSubmissions']] = relationship('ClassCodingSubmissions', foreign_keys='[ClassCodingSubmissions.StudentID]', back_populates='Accounts1')
    ClassEssaySubmissions: Mapped[list['ClassEssaySubmissions']] = relationship('ClassEssaySubmissions', foreign_keys='[ClassEssaySubmissions.GradedBy]', back_populates='Accounts_')
    ClassEssaySubmissions_: Mapped[list['ClassEssaySubmissions']] = relationship('ClassEssaySubmissions', foreign_keys='[ClassEssaySubmissions.StudentID]', back_populates='Accounts1')
    StudentProgress: Mapped[list['StudentProgress']] = relationship('StudentProgress', back_populates='Accounts_')
    ClassQuizSubmissions: Mapped[list['ClassQuizSubmissions']] = relationship('ClassQuizSubmissions', back_populates='Accounts_')
    CodingSubmissions: Mapped[list['CodingSubmissions']] = relationship('CodingSubmissions', foreign_keys='[CodingSubmissions.GradedBy]', back_populates='Accounts_')
    CodingSubmissions_: Mapped[list['CodingSubmissions']] = relationship('CodingSubmissions', foreign_keys='[CodingSubmissions.StudentID]', back_populates='Accounts1')
    EssaySubmissions: Mapped[list['EssaySubmissions']] = relationship('EssaySubmissions', foreign_keys='[EssaySubmissions.GradedBy]', back_populates='Accounts_')
    EssaySubmissions_: Mapped[list['EssaySubmissions']] = relationship('EssaySubmissions', foreign_keys='[EssaySubmissions.StudentID]', back_populates='Accounts1')
    QuizSubmissions: Mapped[list['QuizSubmissions']] = relationship('QuizSubmissions', back_populates='Accounts_')


class Chapters(Base):
    __tablename__ = 'Chapters'
    __table_args__ = (
        ForeignKeyConstraint(['CourseID'], ['Courses.CourseID'], name='FK__Chapters__Course__4F47C5E3'),
        PrimaryKeyConstraint('ChapterID', name='PK__Chapters__0893A34A7CD990AE')
    )

    ChapterID: Mapped[int] = mapped_column(Integer, Identity(start=1, increment=1), primary_key=True)
    CourseID: Mapped[int] = mapped_column(Integer, nullable=False)
    ChapterTitle: Mapped[str] = mapped_column(Unicode(200, 'SQL_Latin1_General_CP1_CI_AS'), nullable=False)
    ChapterDescription: Mapped[Optional[str]] = mapped_column(Unicode(collation='SQL_Latin1_General_CP1_CI_AS'))
    OrderIndex: Mapped[Optional[int]] = mapped_column(Integer)

    Courses_: Mapped['Courses'] = relationship('Courses', back_populates='Chapters')
    Lessons: Mapped[list['Lessons']] = relationship('Lessons', back_populates='Chapters_')


class ClassCourses(Base):
    __tablename__ = 'ClassCourses'
    __table_args__ = (
        ForeignKeyConstraint(['ClassID'], ['Classes.ClassID'], name='FK__ClassCour__Class__3552E9B6'),
        ForeignKeyConstraint(['CourseID'], ['Courses.CourseID'], name='FK__ClassCour__Cours__36470DEF'),
        PrimaryKeyConstraint('ClassID', 'CourseID', name='PK__ClassCou__A78BF0B8FEC16177')
    )

    ClassID: Mapped[int] = mapped_column(Integer, primary_key=True)
    CourseID: Mapped[int] = mapped_column(Integer, primary_key=True)
    AssignedAt: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime, server_default=text('(getdate())'))

    Classes_: Mapped['Classes'] = relationship('Classes', back_populates='ClassCourses')
    Courses_: Mapped['Courses'] = relationship('Courses', back_populates='ClassCourses')


class ClassCodingQuestions(Base):
    __tablename__ = 'ClassCodingQuestions'
    __table_args__ = (
        ForeignKeyConstraint(['ClassID'], ['Classes.ClassID'], name='FK__ClassCodi__Class__17F790F9'),
        ForeignKeyConstraint(['CreatedBy'], ['Accounts.AccountID'], name='FK__ClassCodi__Creat__18EBB532'),
        PrimaryKeyConstraint('ClassCodingQID', name='PK__ClassCod__FE0D48986F36F49D')
    )

    ClassCodingQID: Mapped[int] = mapped_column(Integer, Identity(start=1, increment=1), primary_key=True)
    ClassID: Mapped[int] = mapped_column(Integer, nullable=False)
    CreatedBy: Mapped[int] = mapped_column(Integer, nullable=False)
    Title: Mapped[Optional[str]] = mapped_column(Unicode(300, 'SQL_Latin1_General_CP1_CI_AS'))
    Description: Mapped[Optional[str]] = mapped_column(Unicode(collation='SQL_Latin1_General_CP1_CI_AS'))
    Difficulty: Mapped[Optional[str]] = mapped_column(Unicode(50, 'SQL_Latin1_General_CP1_CI_AS'))
    JudgeType: Mapped[Optional[str]] = mapped_column(Unicode(20, 'SQL_Latin1_General_CP1_CI_AS'), server_default=text("('Auto')"))
    CreatedAt: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime, server_default=text('(getdate())'))

    Classes_: Mapped['Classes'] = relationship('Classes', back_populates='ClassCodingQuestions')
    Accounts_: Mapped['Accounts'] = relationship('Accounts', back_populates='ClassCodingQuestions')
    ClassCodingSubmissions: Mapped[list['ClassCodingSubmissions']] = relationship('ClassCodingSubmissions', back_populates='ClassCodingQuestions_')
    ClassCodingTestCases: Mapped[list['ClassCodingTestCases']] = relationship('ClassCodingTestCases', back_populates='ClassCodingQuestions_')


class ClassEssayQuestions(Base):
    __tablename__ = 'ClassEssayQuestions'
    __table_args__ = (
        ForeignKeyConstraint(['ClassID'], ['Classes.ClassID'], name='FK__ClassEssa__Class__0B91BA14'),
        ForeignKeyConstraint(['CreatedBy'], ['Accounts.AccountID'], name='FK__ClassEssa__Creat__0C85DE4D'),
        PrimaryKeyConstraint('ClassEssayQID', name='PK__ClassEss__362984BA5A86D266')
    )

    ClassEssayQID: Mapped[int] = mapped_column(Integer, Identity(start=1, increment=1), primary_key=True)
    ClassID: Mapped[int] = mapped_column(Integer, nullable=False)
    QuestionText: Mapped[str] = mapped_column(Unicode(collation='SQL_Latin1_General_CP1_CI_AS'), nullable=False)
    CreatedBy: Mapped[int] = mapped_column(Integer, nullable=False)
    MaxScore: Mapped[Optional[decimal.Decimal]] = mapped_column(DECIMAL(7, 2))
    CreatedAt: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime, server_default=text('(getdate())'))

    Classes_: Mapped['Classes'] = relationship('Classes', back_populates='ClassEssayQuestions')
    Accounts_: Mapped['Accounts'] = relationship('Accounts', back_populates='ClassEssayQuestions')
    ClassEssaySubmissions: Mapped[list['ClassEssaySubmissions']] = relationship('ClassEssaySubmissions', back_populates='ClassEssayQuestions_')


class ClassQuizQuestions(Base):
    __tablename__ = 'ClassQuizQuestions'
    __table_args__ = (
        ForeignKeyConstraint(['ClassID'], ['Classes.ClassID'], name='FK__ClassQuiz__Class__7C4F7684'),
        ForeignKeyConstraint(['CreatedBy'], ['Accounts.AccountID'], name='FK__ClassQuiz__Creat__7D439ABD'),
        PrimaryKeyConstraint('ClassQuizQID', name='PK__ClassQui__6F44FCD0983AD801')
    )

    ClassQuizQID: Mapped[int] = mapped_column(Integer, Identity(start=1, increment=1), primary_key=True)
    ClassID: Mapped[int] = mapped_column(Integer, nullable=False)
    QuestionText: Mapped[str] = mapped_column(Unicode(collation='SQL_Latin1_General_CP1_CI_AS'), nullable=False)
    CreatedBy: Mapped[int] = mapped_column(Integer, nullable=False)
    CodeSnippet: Mapped[Optional[str]] = mapped_column(Unicode(collation='SQL_Latin1_General_CP1_CI_AS'))
    CreatedAt: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime, server_default=text('(getdate())'))

    Classes_: Mapped['Classes'] = relationship('Classes', back_populates='ClassQuizQuestions')
    Accounts_: Mapped['Accounts'] = relationship('Accounts', back_populates='ClassQuizQuestions')
    ClassQuizOptions: Mapped[list['ClassQuizOptions']] = relationship('ClassQuizOptions', back_populates='ClassQuizQuestions_')
    ClassQuizSubmissions: Mapped[list['ClassQuizSubmissions']] = relationship('ClassQuizSubmissions', back_populates='ClassQuizQuestions_')


class ClassStudents(Base):
    __tablename__ = 'ClassStudents'
    __table_args__ = (
        ForeignKeyConstraint(['ClassID'], ['Classes.ClassID'], name='FK__ClassStud__Class__4F7CD00D'),
        ForeignKeyConstraint(['StudentID'], ['Accounts.AccountID'], name='FK__ClassStud__Stude__5070F446'),
        PrimaryKeyConstraint('ClassID', 'StudentID', name='PK__ClassStu__483575074363FF05')
    )

    ClassID: Mapped[int] = mapped_column(Integer, primary_key=True)
    StudentID: Mapped[int] = mapped_column(Integer, primary_key=True)
    JoinedAt: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime, server_default=text('(getdate())'))
    Status: Mapped[Optional[str]] = mapped_column(Unicode(50, 'SQL_Latin1_General_CP1_CI_AS'), server_default=text("('Pending')"))

    Classes_: Mapped['Classes'] = relationship('Classes', back_populates='ClassStudents')
    Accounts_: Mapped['Accounts'] = relationship('Accounts', back_populates='ClassStudents')


class ClassTeachers(Base):
    __tablename__ = 'ClassTeachers'
    __table_args__ = (
        ForeignKeyConstraint(['ClassID'], ['Classes.ClassID'], name='FK__ClassTeac__Class__4AB81AF0'),
        ForeignKeyConstraint(['TeacherID'], ['Accounts.AccountID'], name='FK__ClassTeac__Teach__4BAC3F29'),
        PrimaryKeyConstraint('ClassID', 'TeacherID', name='PK__ClassTea__95C602347E2112B7')
    )

    ClassID: Mapped[int] = mapped_column(Integer, primary_key=True)
    TeacherID: Mapped[int] = mapped_column(Integer, primary_key=True)
    AssignedAt: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime, server_default=text('(getdate())'))

    Classes_: Mapped['Classes'] = relationship('Classes', back_populates='ClassTeachers')
    Accounts_: Mapped['Accounts'] = relationship('Accounts', back_populates='ClassTeachers')


class Lessons(Base):
    __tablename__ = 'Lessons'
    __table_args__ = (
        ForeignKeyConstraint(['ChapterID'], ['Chapters.ChapterID'], name='FK__Lessons__Chapter__503BEA1C'),
        ForeignKeyConstraint(['CourseID'], ['Courses.CourseID'], name='FK__Lessons__CourseI__4316F928'),
        PrimaryKeyConstraint('LessonID', name='PK__Lessons__B084ACB0DD28A491')
    )

    LessonID: Mapped[int] = mapped_column(Integer, Identity(start=1, increment=1), primary_key=True)
    CourseID: Mapped[int] = mapped_column(Integer, nullable=False)
    LessonTitle: Mapped[str] = mapped_column(Unicode(200, 'SQL_Latin1_General_CP1_CI_AS'), nullable=False)
    LessonContent: Mapped[Optional[str]] = mapped_column(Unicode(collation='SQL_Latin1_General_CP1_CI_AS'))
    CreatedAt: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime, server_default=text('(getdate())'))
    ChapterID: Mapped[Optional[int]] = mapped_column(Integer)
    OrderIndex: Mapped[Optional[int]] = mapped_column(Integer)

    Chapters_: Mapped[Optional['Chapters']] = relationship('Chapters', back_populates='Lessons')
    Courses_: Mapped['Courses'] = relationship('Courses', back_populates='Lessons')
    CodingQuestions: Mapped[list['CodingQuestions']] = relationship('CodingQuestions', back_populates='Lessons_')
    EssayQuestions: Mapped[list['EssayQuestions']] = relationship('EssayQuestions', back_populates='Lessons_')
    LessonContents: Mapped[list['LessonContents']] = relationship('LessonContents', back_populates='Lessons_')
    QuizQuestions: Mapped[list['QuizQuestions']] = relationship('QuizQuestions', back_populates='Lessons_')
    StudentProgress: Mapped[list['StudentProgress']] = relationship('StudentProgress', back_populates='Lessons_')


class ClassCodingSubmissions(Base):
    __tablename__ = 'ClassCodingSubmissions'
    __table_args__ = (
        ForeignKeyConstraint(['ClassCodingQID'], ['ClassCodingQuestions.ClassCodingQID'], name='FK__ClassCodi__Class__2180FB33'),
        ForeignKeyConstraint(['ClassID'], ['Classes.ClassID'], name='FK__ClassCodi__Class__208CD6FA'),
        ForeignKeyConstraint(['GradedBy'], ['Accounts.AccountID'], name='FK__ClassCodi__Grade__236943A5'),
        ForeignKeyConstraint(['StudentID'], ['Accounts.AccountID'], name='FK__ClassCodi__Stude__22751F6C'),
        PrimaryKeyConstraint('SubmissionID', name='PK__ClassCod__449EE1051E1E3C76')
    )

    SubmissionID: Mapped[int] = mapped_column(Integer, Identity(start=1, increment=1), primary_key=True)
    ClassID: Mapped[int] = mapped_column(Integer, nullable=False)
    ClassCodingQID: Mapped[int] = mapped_column(Integer, nullable=False)
    StudentID: Mapped[int] = mapped_column(Integer, nullable=False)
    CodeSubmitted: Mapped[str] = mapped_column(Unicode(collation='SQL_Latin1_General_CP1_CI_AS'), nullable=False)
    Language: Mapped[str] = mapped_column(Unicode(50, 'SQL_Latin1_General_CP1_CI_AS'), nullable=False)
    Status: Mapped[Optional[str]] = mapped_column(Unicode(50, 'SQL_Latin1_General_CP1_CI_AS'))
    RunDetails: Mapped[Optional[str]] = mapped_column(Unicode(collation='SQL_Latin1_General_CP1_CI_AS'))
    SubmittedAt: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime, server_default=text('(getdate())'))
    Score: Mapped[Optional[decimal.Decimal]] = mapped_column(DECIMAL(7, 2))
    TeacherFeedback: Mapped[Optional[str]] = mapped_column(Unicode(collation='SQL_Latin1_General_CP1_CI_AS'))
    GradedBy: Mapped[Optional[int]] = mapped_column(Integer)
    GradedAt: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime)

    ClassCodingQuestions_: Mapped['ClassCodingQuestions'] = relationship('ClassCodingQuestions', back_populates='ClassCodingSubmissions')
    Classes_: Mapped['Classes'] = relationship('Classes', back_populates='ClassCodingSubmissions')
    Accounts_: Mapped[Optional['Accounts']] = relationship('Accounts', foreign_keys=[GradedBy], back_populates='ClassCodingSubmissions')
    Accounts1: Mapped['Accounts'] = relationship('Accounts', foreign_keys=[StudentID], back_populates='ClassCodingSubmissions_')


class ClassCodingTestCases(Base):
    __tablename__ = 'ClassCodingTestCases'
    __table_args__ = (
        ForeignKeyConstraint(['ClassCodingQID'], ['ClassCodingQuestions.ClassCodingQID'], name='FK__ClassCodi__Class__1CBC4616'),
        PrimaryKeyConstraint('TestCaseID', name='PK__ClassCod__D2074B74F74587FE')
    )

    TestCaseID: Mapped[int] = mapped_column(Integer, Identity(start=1, increment=1), primary_key=True)
    ClassCodingQID: Mapped[int] = mapped_column(Integer, nullable=False)
    Input: Mapped[Optional[str]] = mapped_column(Unicode(collation='SQL_Latin1_General_CP1_CI_AS'))
    ExpectedOutput: Mapped[Optional[str]] = mapped_column(Unicode(collation='SQL_Latin1_General_CP1_CI_AS'))
    IsHidden: Mapped[Optional[bool]] = mapped_column(Boolean, server_default=text('((0))'))

    ClassCodingQuestions_: Mapped['ClassCodingQuestions'] = relationship('ClassCodingQuestions', back_populates='ClassCodingTestCases')


class ClassEssaySubmissions(Base):
    __tablename__ = 'ClassEssaySubmissions'
    __table_args__ = (
        ForeignKeyConstraint(['ClassEssayQID'], ['ClassEssayQuestions.ClassEssayQID'], name='FK__ClassEssa__Class__114A936A'),
        ForeignKeyConstraint(['ClassID'], ['Classes.ClassID'], name='FK__ClassEssa__Class__10566F31'),
        ForeignKeyConstraint(['GradedBy'], ['Accounts.AccountID'], name='FK__ClassEssa__Grade__1332DBDC'),
        ForeignKeyConstraint(['StudentID'], ['Accounts.AccountID'], name='FK__ClassEssa__Stude__123EB7A3'),
        PrimaryKeyConstraint('SubmissionID', name='PK__ClassEss__449EE1057F00C710')
    )

    SubmissionID: Mapped[int] = mapped_column(Integer, Identity(start=1, increment=1), primary_key=True)
    ClassID: Mapped[int] = mapped_column(Integer, nullable=False)
    ClassEssayQID: Mapped[int] = mapped_column(Integer, nullable=False)
    StudentID: Mapped[int] = mapped_column(Integer, nullable=False)
    AnswerText: Mapped[Optional[str]] = mapped_column(Unicode(collation='SQL_Latin1_General_CP1_CI_AS'))
    SubmittedAt: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime, server_default=text('(getdate())'))
    Score: Mapped[Optional[decimal.Decimal]] = mapped_column(DECIMAL(7, 2))
    TeacherFeedback: Mapped[Optional[str]] = mapped_column(Unicode(collation='SQL_Latin1_General_CP1_CI_AS'))
    GradedBy: Mapped[Optional[int]] = mapped_column(Integer)
    GradedAt: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime)

    ClassEssayQuestions_: Mapped['ClassEssayQuestions'] = relationship('ClassEssayQuestions', back_populates='ClassEssaySubmissions')
    Classes_: Mapped['Classes'] = relationship('Classes', back_populates='ClassEssaySubmissions')
    Accounts_: Mapped[Optional['Accounts']] = relationship('Accounts', foreign_keys=[GradedBy], back_populates='ClassEssaySubmissions')
    Accounts1: Mapped['Accounts'] = relationship('Accounts', foreign_keys=[StudentID], back_populates='ClassEssaySubmissions_')


class ClassQuizOptions(Base):
    __tablename__ = 'ClassQuizOptions'
    __table_args__ = (
        ForeignKeyConstraint(['ClassQuizQID'], ['ClassQuizQuestions.ClassQuizQID'], name='FK__ClassQuiz__Class__01142BA1'),
        PrimaryKeyConstraint('OptionID', name='PK__ClassQui__92C7A1DF7928BBA0')
    )

    OptionID: Mapped[int] = mapped_column(Integer, Identity(start=1, increment=1), primary_key=True)
    ClassQuizQID: Mapped[int] = mapped_column(Integer, nullable=False)
    OptionText: Mapped[str] = mapped_column(Unicode(collation='SQL_Latin1_General_CP1_CI_AS'), nullable=False)
    IsCorrect: Mapped[Optional[bool]] = mapped_column(Boolean, server_default=text('((0))'))

    ClassQuizQuestions_: Mapped['ClassQuizQuestions'] = relationship('ClassQuizQuestions', back_populates='ClassQuizOptions')
    ClassQuizSubmissions: Mapped[list['ClassQuizSubmissions']] = relationship('ClassQuizSubmissions', back_populates='ClassQuizOptions_')


class CodingQuestions(Base):
    __tablename__ = 'CodingQuestions'
    __table_args__ = (
        ForeignKeyConstraint(['LessonID'], ['Lessons.LessonID'], name='FK__CodingQue__Lesso__6E01572D'),
        PrimaryKeyConstraint('CodingQID', name='PK__CodingQu__9477EC3D4C7648AB')
    )

    CodingQID: Mapped[int] = mapped_column(Integer, Identity(start=1, increment=1), primary_key=True)
    LessonID: Mapped[int] = mapped_column(Integer, nullable=False)
    Title: Mapped[Optional[str]] = mapped_column(Unicode(300, 'SQL_Latin1_General_CP1_CI_AS'))
    Description: Mapped[Optional[str]] = mapped_column(Unicode(collation='SQL_Latin1_General_CP1_CI_AS'))
    Difficulty: Mapped[Optional[str]] = mapped_column(Unicode(50, 'SQL_Latin1_General_CP1_CI_AS'))
    JudgeType: Mapped[Optional[str]] = mapped_column(Unicode(20, 'SQL_Latin1_General_CP1_CI_AS'), server_default=text("('Auto')"))
    CreatedAt: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime, server_default=text('(getdate())'))

    Lessons_: Mapped['Lessons'] = relationship('Lessons', back_populates='CodingQuestions')
    CodingSubmissions: Mapped[list['CodingSubmissions']] = relationship('CodingSubmissions', back_populates='CodingQuestions_')
    CodingTestCases: Mapped[list['CodingTestCases']] = relationship('CodingTestCases', back_populates='CodingQuestions_')


class EssayQuestions(Base):
    __tablename__ = 'EssayQuestions'
    __table_args__ = (
        ForeignKeyConstraint(['LessonID'], ['Lessons.LessonID'], name='FK__EssayQues__Lesso__628FA481'),
        PrimaryKeyConstraint('EssayQID', name='PK__EssayQue__401E4D1C510B36C7')
    )

    EssayQID: Mapped[int] = mapped_column(Integer, Identity(start=1, increment=1), primary_key=True)
    LessonID: Mapped[int] = mapped_column(Integer, nullable=False)
    QuestionText: Mapped[str] = mapped_column(Unicode(collation='SQL_Latin1_General_CP1_CI_AS'), nullable=False)
    MaxScore: Mapped[Optional[decimal.Decimal]] = mapped_column(DECIMAL(7, 2))
    CreatedAt: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime, server_default=text('(getdate())'))

    Lessons_: Mapped['Lessons'] = relationship('Lessons', back_populates='EssayQuestions')
    EssaySubmissions: Mapped[list['EssaySubmissions']] = relationship('EssaySubmissions', back_populates='EssayQuestions_')


class LessonContents(Base):
    __tablename__ = 'LessonContents'
    __table_args__ = (
        ForeignKeyConstraint(['ContentType'], ['ContentBlockTypes.BlockTypeID'], name='FK_LessonContents_ContentBlockTypes'),
        ForeignKeyConstraint(['LessonID'], ['Lessons.LessonID'], ondelete='CASCADE', name='FK_LessonContents_Lessons'),
        ForeignKeyConstraint(['ParentContentID'], ['LessonContents.ContentID'], name='FK_LessonContents_Parent'),
        PrimaryKeyConstraint('ContentID', name='PK__LessonCo__2907A87E829DE27F')
    )

    ContentID: Mapped[int] = mapped_column(Integer, Identity(start=1, increment=1), primary_key=True)
    LessonID: Mapped[int] = mapped_column(Integer, nullable=False)
    ParentContentID: Mapped[Optional[int]] = mapped_column(Integer)
    ContentType: Mapped[Optional[int]] = mapped_column(Integer)
    Title: Mapped[Optional[str]] = mapped_column(Unicode(200, 'SQL_Latin1_General_CP1_CI_AS'))
    Content: Mapped[Optional[str]] = mapped_column(Unicode(collation='SQL_Latin1_General_CP1_CI_AS'))
    OrderIndex: Mapped[Optional[int]] = mapped_column(Integer)
    Metadata: Mapped[Optional[str]] = mapped_column(Unicode(collation='SQL_Latin1_General_CP1_CI_AS'))
    Label: Mapped[Optional[str]] = mapped_column(Unicode(50, 'SQL_Latin1_General_CP1_CI_AS'))
    CreatedAt: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime, server_default=text('(getdate())'))

    ContentBlockTypes_: Mapped[Optional['ContentBlockTypes']] = relationship('ContentBlockTypes', back_populates='LessonContents')
    Lessons_: Mapped['Lessons'] = relationship('Lessons', back_populates='LessonContents')
    LessonContents: Mapped[Optional['LessonContents']] = relationship('LessonContents', remote_side=[ContentID], back_populates='LessonContents_reverse')
    LessonContents_reverse: Mapped[list['LessonContents']] = relationship('LessonContents', remote_side=[ParentContentID], back_populates='LessonContents')
    LessonContentImages: Mapped[list['LessonContentImages']] = relationship('LessonContentImages', back_populates='LessonContents_')


class QuizQuestions(Base):
    __tablename__ = 'QuizQuestions'
    __table_args__ = (
        ForeignKeyConstraint(['LessonID'], ['Lessons.LessonID'], name='FK__QuizQuest__Lesso__5441852A'),
        PrimaryKeyConstraint('QuizQID', name='PK__QuizQues__2DEAA5F71B4F0AFF')
    )

    QuizQID: Mapped[int] = mapped_column(Integer, Identity(start=1, increment=1), primary_key=True)
    LessonID: Mapped[int] = mapped_column(Integer, nullable=False)
    QuestionText: Mapped[str] = mapped_column(Unicode(collation='SQL_Latin1_General_CP1_CI_AS'), nullable=False)
    CodeSnippet: Mapped[Optional[str]] = mapped_column(Unicode(collation='SQL_Latin1_General_CP1_CI_AS'))
    CreatedAt: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime, server_default=text('(getdate())'))

    Lessons_: Mapped['Lessons'] = relationship('Lessons', back_populates='QuizQuestions')
    QuizOptions: Mapped[list['QuizOptions']] = relationship('QuizOptions', back_populates='QuizQuestions_')
    QuizSubmissions: Mapped[list['QuizSubmissions']] = relationship('QuizSubmissions', back_populates='QuizQuestions_')


class StudentProgress(Base):
    __tablename__ = 'StudentProgress'
    __table_args__ = (
        ForeignKeyConstraint(['ClassID'], ['Classes.ClassID'], name='FK_StudentProgress_Class'),
        ForeignKeyConstraint(['LessonID'], ['Lessons.LessonID'], name='FK_StudentProgress_Lesson'),
        ForeignKeyConstraint(['StudentID'], ['Accounts.AccountID'], name='FK_StudentProgress_Student'),
        PrimaryKeyConstraint('ProgressID', name='PK__StudentP__BAE29C85341E6B5C'),
        Index('UQ_StudentLesson', 'StudentID', 'LessonID', 'ClassID', unique=True)
    )

    ProgressID: Mapped[int] = mapped_column(Integer, Identity(start=1, increment=1), primary_key=True)
    StudentID: Mapped[int] = mapped_column(Integer, nullable=False)
    LessonID: Mapped[int] = mapped_column(Integer, nullable=False)
    Status: Mapped[str] = mapped_column(Unicode(50, 'SQL_Latin1_General_CP1_CI_AS'), nullable=False, server_default=text("('Not Started')"))
    ClassID: Mapped[Optional[int]] = mapped_column(Integer)
    LastAccessed: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime, server_default=text('(getdate())'))
    Score: Mapped[Optional[decimal.Decimal]] = mapped_column(DECIMAL(7, 2))
    CompletedAt: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime)

    Classes_: Mapped[Optional['Classes']] = relationship('Classes', back_populates='StudentProgress')
    Lessons_: Mapped['Lessons'] = relationship('Lessons', back_populates='StudentProgress')
    Accounts_: Mapped['Accounts'] = relationship('Accounts', back_populates='StudentProgress')


class ClassQuizSubmissions(Base):
    __tablename__ = 'ClassQuizSubmissions'
    __table_args__ = (
        ForeignKeyConstraint(['ClassID'], ['Classes.ClassID'], name='FK__ClassQuiz__Class__04E4BC85'),
        ForeignKeyConstraint(['ClassQuizQID'], ['ClassQuizQuestions.ClassQuizQID'], name='FK__ClassQuiz__Class__05D8E0BE'),
        ForeignKeyConstraint(['SelectedOptionID'], ['ClassQuizOptions.OptionID'], name='FK__ClassQuiz__Selec__07C12930'),
        ForeignKeyConstraint(['StudentID'], ['Accounts.AccountID'], name='FK__ClassQuiz__Stude__06CD04F7'),
        PrimaryKeyConstraint('SubmissionID', name='PK__ClassQui__449EE1058E77C93C')
    )

    SubmissionID: Mapped[int] = mapped_column(Integer, Identity(start=1, increment=1), primary_key=True)
    ClassID: Mapped[int] = mapped_column(Integer, nullable=False)
    ClassQuizQID: Mapped[int] = mapped_column(Integer, nullable=False)
    StudentID: Mapped[int] = mapped_column(Integer, nullable=False)
    SelectedOptionID: Mapped[Optional[int]] = mapped_column(Integer)
    SubmittedAt: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime, server_default=text('(getdate())'))

    Classes_: Mapped['Classes'] = relationship('Classes', back_populates='ClassQuizSubmissions')
    ClassQuizQuestions_: Mapped['ClassQuizQuestions'] = relationship('ClassQuizQuestions', back_populates='ClassQuizSubmissions')
    ClassQuizOptions_: Mapped[Optional['ClassQuizOptions']] = relationship('ClassQuizOptions', back_populates='ClassQuizSubmissions')
    Accounts_: Mapped['Accounts'] = relationship('Accounts', back_populates='ClassQuizSubmissions')


class CodingSubmissions(Base):
    __tablename__ = 'CodingSubmissions'
    __table_args__ = (
        ForeignKeyConstraint(['ClassID'], ['Classes.ClassID'], name='FK__CodingSub__Class__75A278F5'),
        ForeignKeyConstraint(['CodingQID'], ['CodingQuestions.CodingQID'], name='FK__CodingSub__Codin__76969D2E'),
        ForeignKeyConstraint(['GradedBy'], ['Accounts.AccountID'], name='FK__CodingSub__Grade__787EE5A0'),
        ForeignKeyConstraint(['StudentID'], ['Accounts.AccountID'], name='FK__CodingSub__Stude__778AC167'),
        PrimaryKeyConstraint('SubmissionID', name='PK__CodingSu__449EE105ED4D853C')
    )

    SubmissionID: Mapped[int] = mapped_column(Integer, Identity(start=1, increment=1), primary_key=True)
    ClassID: Mapped[int] = mapped_column(Integer, nullable=False)
    CodingQID: Mapped[int] = mapped_column(Integer, nullable=False)
    StudentID: Mapped[int] = mapped_column(Integer, nullable=False)
    CodeSubmitted: Mapped[str] = mapped_column(Unicode(collation='SQL_Latin1_General_CP1_CI_AS'), nullable=False)
    Language: Mapped[str] = mapped_column(Unicode(50, 'SQL_Latin1_General_CP1_CI_AS'), nullable=False)
    Status: Mapped[Optional[str]] = mapped_column(Unicode(50, 'SQL_Latin1_General_CP1_CI_AS'))
    RunDetails: Mapped[Optional[str]] = mapped_column(Unicode(collation='SQL_Latin1_General_CP1_CI_AS'))
    SubmittedAt: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime, server_default=text('(getdate())'))
    Score: Mapped[Optional[decimal.Decimal]] = mapped_column(DECIMAL(7, 2))
    TeacherFeedback: Mapped[Optional[str]] = mapped_column(Unicode(collation='SQL_Latin1_General_CP1_CI_AS'))
    GradedBy: Mapped[Optional[int]] = mapped_column(Integer)
    GradedAt: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime)

    Classes_: Mapped['Classes'] = relationship('Classes', back_populates='CodingSubmissions')
    CodingQuestions_: Mapped['CodingQuestions'] = relationship('CodingQuestions', back_populates='CodingSubmissions')
    Accounts_: Mapped[Optional['Accounts']] = relationship('Accounts', foreign_keys=[GradedBy], back_populates='CodingSubmissions')
    Accounts1: Mapped['Accounts'] = relationship('Accounts', foreign_keys=[StudentID], back_populates='CodingSubmissions_')


class CodingTestCases(Base):
    __tablename__ = 'CodingTestCases'
    __table_args__ = (
        ForeignKeyConstraint(['CodingQID'], ['CodingQuestions.CodingQID'], name='FK__CodingTes__Codin__71D1E811'),
        PrimaryKeyConstraint('TestCaseID', name='PK__CodingTe__D2074B7495C0EE9F')
    )

    TestCaseID: Mapped[int] = mapped_column(Integer, Identity(start=1, increment=1), primary_key=True)
    CodingQID: Mapped[int] = mapped_column(Integer, nullable=False)
    Input: Mapped[Optional[str]] = mapped_column(Unicode(collation='SQL_Latin1_General_CP1_CI_AS'))
    ExpectedOutput: Mapped[Optional[str]] = mapped_column(Unicode(collation='SQL_Latin1_General_CP1_CI_AS'))
    IsHidden: Mapped[Optional[bool]] = mapped_column(Boolean, server_default=text('((0))'))

    CodingQuestions_: Mapped['CodingQuestions'] = relationship('CodingQuestions', back_populates='CodingTestCases')


class EssaySubmissions(Base):
    __tablename__ = 'EssaySubmissions'
    __table_args__ = (
        ForeignKeyConstraint(['ClassID'], ['Classes.ClassID'], name='FK__EssaySubm__Class__66603565'),
        ForeignKeyConstraint(['EssayQID'], ['EssayQuestions.EssayQID'], name='FK__EssaySubm__Essay__6754599E'),
        ForeignKeyConstraint(['GradedBy'], ['Accounts.AccountID'], name='FK__EssaySubm__Grade__693CA210'),
        ForeignKeyConstraint(['StudentID'], ['Accounts.AccountID'], name='FK__EssaySubm__Stude__68487DD7'),
        PrimaryKeyConstraint('SubmissionID', name='PK__EssaySub__449EE1052AFF0D05')
    )

    SubmissionID: Mapped[int] = mapped_column(Integer, Identity(start=1, increment=1), primary_key=True)
    ClassID: Mapped[int] = mapped_column(Integer, nullable=False)
    EssayQID: Mapped[int] = mapped_column(Integer, nullable=False)
    StudentID: Mapped[int] = mapped_column(Integer, nullable=False)
    AnswerText: Mapped[Optional[str]] = mapped_column(Unicode(collation='SQL_Latin1_General_CP1_CI_AS'))
    SubmittedAt: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime, server_default=text('(getdate())'))
    Score: Mapped[Optional[decimal.Decimal]] = mapped_column(DECIMAL(7, 2))
    TeacherFeedback: Mapped[Optional[str]] = mapped_column(Unicode(collation='SQL_Latin1_General_CP1_CI_AS'))
    GradedBy: Mapped[Optional[int]] = mapped_column(Integer)
    GradedAt: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime)

    Classes_: Mapped['Classes'] = relationship('Classes', back_populates='EssaySubmissions')
    EssayQuestions_: Mapped['EssayQuestions'] = relationship('EssayQuestions', back_populates='EssaySubmissions')
    Accounts_: Mapped[Optional['Accounts']] = relationship('Accounts', foreign_keys=[GradedBy], back_populates='EssaySubmissions')
    Accounts1: Mapped['Accounts'] = relationship('Accounts', foreign_keys=[StudentID], back_populates='EssaySubmissions_')


class LessonContentImages(Base):
    __tablename__ = 'LessonContentImages'
    __table_args__ = (
        ForeignKeyConstraint(['ContentID'], ['LessonContents.ContentID'], ondelete='CASCADE', name='FK_LessonContentImages_LessonContents'),
        PrimaryKeyConstraint('ImageID', name='PK__LessonCo__7516F4EC52F76290')
    )

    ImageID: Mapped[int] = mapped_column(Integer, Identity(start=1, increment=1), primary_key=True)
    ContentID: Mapped[int] = mapped_column(Integer, nullable=False)
    ImageUrl: Mapped[Optional[str]] = mapped_column(Unicode(500, 'SQL_Latin1_General_CP1_CI_AS'))
    ImageData: Mapped[Optional[bytes]] = mapped_column(LargeBinary)
    Caption: Mapped[Optional[str]] = mapped_column(Unicode(255, 'SQL_Latin1_General_CP1_CI_AS'))
    OrderIndex: Mapped[Optional[int]] = mapped_column(Integer)
    CreatedAt: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime, server_default=text('(getdate())'))

    LessonContents_: Mapped['LessonContents'] = relationship('LessonContents', back_populates='LessonContentImages')


class QuizOptions(Base):
    __tablename__ = 'QuizOptions'
    __table_args__ = (
        ForeignKeyConstraint(['QuizQID'], ['QuizQuestions.QuizQID'], name='FK__QuizOptio__QuizQ__5812160E'),
        PrimaryKeyConstraint('OptionID', name='PK__QuizOpti__92C7A1DF27CC33FB')
    )

    OptionID: Mapped[int] = mapped_column(Integer, Identity(start=1, increment=1), primary_key=True)
    QuizQID: Mapped[int] = mapped_column(Integer, nullable=False)
    OptionText: Mapped[str] = mapped_column(Unicode(collation='SQL_Latin1_General_CP1_CI_AS'), nullable=False)
    IsCorrect: Mapped[Optional[bool]] = mapped_column(Boolean, server_default=text('((0))'))

    QuizQuestions_: Mapped['QuizQuestions'] = relationship('QuizQuestions', back_populates='QuizOptions')
    QuizSubmissions: Mapped[list['QuizSubmissions']] = relationship('QuizSubmissions', back_populates='QuizOptions_')


class QuizSubmissions(Base):
    __tablename__ = 'QuizSubmissions'
    __table_args__ = (
        ForeignKeyConstraint(['ClassID'], ['Classes.ClassID'], name='FK__QuizSubmi__Class__5BE2A6F2'),
        ForeignKeyConstraint(['QuizQID'], ['QuizQuestions.QuizQID'], name='FK__QuizSubmi__QuizQ__5CD6CB2B'),
        ForeignKeyConstraint(['SelectedOptionID'], ['QuizOptions.OptionID'], name='FK__QuizSubmi__Selec__5EBF139D'),
        ForeignKeyConstraint(['StudentID'], ['Accounts.AccountID'], name='FK__QuizSubmi__Stude__5DCAEF64'),
        PrimaryKeyConstraint('SubmissionID', name='PK__QuizSubm__449EE1058EAB4777')
    )

    SubmissionID: Mapped[int] = mapped_column(Integer, Identity(start=1, increment=1), primary_key=True)
    ClassID: Mapped[int] = mapped_column(Integer, nullable=False)
    QuizQID: Mapped[int] = mapped_column(Integer, nullable=False)
    StudentID: Mapped[int] = mapped_column(Integer, nullable=False)
    SelectedOptionID: Mapped[Optional[int]] = mapped_column(Integer)
    SubmittedAt: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime, server_default=text('(getdate())'))

    Classes_: Mapped['Classes'] = relationship('Classes', back_populates='QuizSubmissions')
    QuizQuestions_: Mapped['QuizQuestions'] = relationship('QuizQuestions', back_populates='QuizSubmissions')
    QuizOptions_: Mapped[Optional['QuizOptions']] = relationship('QuizOptions', back_populates='QuizSubmissions')
    Accounts_: Mapped['Accounts'] = relationship('Accounts', back_populates='QuizSubmissions')
