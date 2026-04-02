"""
Static Knowledge Base for the University Query Handling System.
Contains department info, FAQs, and response templates per category.
"""

KNOWLEDGE_BASE = {
    "Admissions": {
        "department": "Admissions Office",
        "email": "admissions@university.edu",
        "phone": "+91-1234-567001",
        "assigned_to": "Dr. Priya Sharma",
        "faqs": [
            {
                "question": "How do I apply for admission?",
                "answer": "Visit the university admissions portal at admissions.university.edu. Fill out the online application form, upload required documents (mark sheets, ID proof, photographs), and pay the application fee. You will receive a confirmation email with your application number."
            },
            {
                "question": "What are the admission deadlines?",
                "answer": "For the upcoming academic session: Early admission closes on March 31, Regular admission closes on May 31, and Late admission (with late fee) closes on June 30."
            },
            {
                "question": "What documents are required for admission?",
                "answer": "Required documents include: 10th & 12th mark sheets, Transfer Certificate, Migration Certificate, Character Certificate, Passport-size photographs (4), Aadhar Card copy, and Category certificate (if applicable)."
            },
            {
                "question": "Is there an entrance exam?",
                "answer": "Yes, most programs require the University Entrance Test (UET). Some programs accept national-level exam scores (JEE, CUET, NEET). Check your specific program requirements on the admissions page."
            },
            {
                "question": "What courses are offered at the university?",
                "answer": "We offer B.Tech (CSE, ECE, ME, CE, EE, IT), B.Sc (Physics, Chemistry, Maths, Biology), BBA, BCA, B.Com, BA (English, History, Political Science), MBA, M.Tech, M.Sc, MCA, MA, and Ph.D programs across all departments."
            },
            {
                "question": "What is the eligibility for B.Tech admission?",
                "answer": "Candidates must have passed 10+2 with Physics, Chemistry, and Mathematics with a minimum of 60% aggregate (55% for reserved categories). A valid JEE Main / CUET / University Entrance Test score is required."
            },
            {
                "question": "What is the eligibility for MBA admission?",
                "answer": "Candidates must hold a Bachelor's degree with minimum 50% aggregate from a recognized university. A valid CAT / MAT / XAT / University Entrance Test score is required. Work experience is preferred but not mandatory."
            },
            {
                "question": "How do I check my admission status?",
                "answer": "Login to the admissions portal with your application number and date of birth. Go to 'Application Status' to view the current stage — submitted, under review, shortlisted, accepted, or rejected."
            },
            {
                "question": "Can I apply for multiple courses simultaneously?",
                "answer": "Yes, you can apply for up to 3 programs in a single application cycle. Each additional program choice requires a separate application fee of Rs. 500. Preference order must be indicated during application."
            },
            {
                "question": "Is there a management quota for admission?",
                "answer": "Yes, up to 15% of seats are available under management quota. These seats have a higher fee structure. Apply through the special admission window that opens in July. Merit-based selection still applies within this quota."
            },
            {
                "question": "What is the fee for the application form?",
                "answer": "The application fee is Rs. 1,000 for general category and Rs. 500 for SC/ST/PwD candidates. Payment can be made online via Net Banking, UPI, or Debit/Credit Card. The fee is non-refundable."
            },
            {
                "question": "How does the merit list work?",
                "answer": "Merit lists are prepared based on entrance exam scores (60% weightage) and 12th marks (40% weightage). Three rounds of merit lists are published — after each round, selected candidates must confirm their seat within 7 days by paying the admission fee."
            },
            {
                "question": "Is there lateral entry admission for diploma holders?",
                "answer": "Yes, diploma holders can apply for lateral entry into the 2nd year of B.Tech programs. Eligibility requires a diploma in relevant engineering branch with minimum 60% aggregate. Admission is through a separate lateral entry test held in June."
            },
            {
                "question": "Can NRI students apply for admission?",
                "answer": "Yes, 5% of seats in each program are reserved for NRI/NRI-sponsored candidates. They must apply through the NRI admission portal with additional documents — passport copy, NRI status proof, and sponsor's income certificate. Fees are charged in USD."
            },
            {
                "question": "What is the age limit for admission?",
                "answer": "For undergraduate programs, candidates must be at least 17 years old as of October 1 of the admission year. There is no upper age limit for postgraduate and doctoral programs."
            },
            {
                "question": "How do I get admission under sports quota?",
                "answer": "Sports quota applicants must have represented their state/national team or secured top 3 positions in university-level competitions. Submit sports certificates along with the application. A sports trial is conducted on campus in June."
            },
            {
                "question": "What is the counseling process?",
                "answer": "After merit list publication, shortlisted candidates are called for counseling rounds. Bring original documents for verification. Seat allotment is based on merit rank and program preference. On-spot admission confirmation requires paying the first semester fee."
            },
            {
                "question": "Can I transfer from another university?",
                "answer": "Transfer admissions are accepted in the 2nd or 3rd year subject to seat availability and credit equivalence. Apply with a No Objection Certificate from your current university, transcript, and syllabus copy. A transfer committee evaluates each case."
            },
            {
                "question": "Is there a gap year policy?",
                "answer": "Candidates with a gap of up to 2 years after 12th are eligible for undergraduate admission. A gap certificate (self-declaration affidavit) must be submitted. For gaps beyond 2 years, special approval from the Admissions Committee is required."
            },
            {
                "question": "What are the reservation categories?",
                "answer": "Reservations follow government norms: SC (15%), ST (7.5%), OBC-NCL (27%), EWS (10%), PwD (5% horizontal). Candidates must provide valid category certificates issued by competent authority. Certificates are verified during counseling."
            },
            {
                "question": "How do I cancel my admission?",
                "answer": "Submit an admission cancellation request on the portal along with your original admission letter and fee receipts. Cancellation before classes start gets a full refund minus Rs. 1,000 processing fee. After that, the standard refund policy applies."
            },
            {
                "question": "When do classes start for new students?",
                "answer": "The academic session for new students typically begins in the first week of August. An orientation program is held in the last week of July covering campus tour, department introduction, and registration formalities."
            },
            {
                "question": "Is there an admission helpline?",
                "answer": "Yes, the Admissions Helpline is available at +91-1234-567001 from 9 AM to 6 PM on all working days. You can also email admissions@university.edu or use the live chat feature on the admissions portal for quick assistance."
            },
            {
                "question": "What is the selection criteria for Ph.D admission?",
                "answer": "Ph.D admission requires a Master's degree with 55% aggregate and a valid UGC-NET/GATE/University Research Aptitude Test score. Shortlisted candidates go through a research proposal presentation and interview with the departmental committee."
            },
            {
                "question": "Do you accept CUET scores?",
                "answer": "Yes, CUET scores are accepted for all undergraduate programs. For B.Tech, JEE Main scores are also accepted. CUET score should be from the current or immediately preceding year. Score validity is one academic session only."
            },
            {
                "question": "How do I apply for admission as an international student?",
                "answer": "International students apply through the International Admissions portal. Required documents include passport, academic transcripts with equivalence certificate, English proficiency proof (IELTS/TOEFL), and a valid student visa. A separate orientation is arranged."
            },
            {
                "question": "What is the process for B.Ed admission?",
                "answer": "B.Ed admission requires a Bachelor's degree with 50% aggregate. Candidates must qualify the state-level B.Ed entrance exam or the university's own test. Preference is given to candidates with teaching experience. The program is 2 years full-time."
            },
            {
                "question": "Can I change my branch after admission?",
                "answer": "Branch change is allowed after the first year based on CGPA and seat availability. Students with 8.0+ CGPA in the first year can apply. The branch change committee reviews applications in July. Maximum 5% of branch seats are available for transfer."
            },
            {
                "question": "What is the admission process for distance learning programs?",
                "answer": "Distance learning programs (MBA, MCA, MA, M.Com) have a simplified admission process. Apply online, no entrance exam required. Eligibility is based on qualifying degree marks. Classes are held on weekends or through online mode with recorded lectures."
            },
            {
                "question": "Are there any entrance exam coaching or preparation resources?",
                "answer": "The university provides free online mock tests for its entrance exam on the admissions portal. Previous year question papers are available for download. The exam pattern, syllabus, and sample papers are published 3 months before the exam date."
            },
            {
                "question": "What happens if I lose my admission letter?",
                "answer": "Request a duplicate admission letter through the Admissions Office by submitting an FIR copy and an affidavit on Rs. 100 stamp paper. A duplicate letter is issued within 5 working days with a fee of Rs. 500."
            },
            {
                "question": "Is there a waiting list system?",
                "answer": "Yes, if all seats are filled in your preferred program, you are placed on a waiting list ranked by merit. As seats become available through cancellations, waiting list candidates are offered admission via email and SMS. Typically, up to 3 waiting list rounds are held."
            },
            {
                "question": "What is the anti-ragging policy during admission?",
                "answer": "All admitted students and their parents must sign an anti-ragging affidavit (available on the UGC portal). Ragging in any form leads to immediate expulsion, FIR, and cancellation of admission. An anti-ragging helpline operates 24/7."
            },
            {
                "question": "Can I defer my admission to the next year?",
                "answer": "Admission deferral is allowed for one academic session only, on valid grounds such as medical emergencies or national-level competitive exam preparation. Submit a deferral request with supporting documents within 30 days of admission. A non-refundable retention fee of Rs. 10,000 applies."
            },
            {
                "question": "What is the admission process for M.Tech programs?",
                "answer": "M.Tech admission requires a B.Tech/B.E degree with 60% aggregate and a valid GATE score. Candidates without GATE may apply for self-financed seats through the university entrance test. Sponsored candidates from industry are also considered with relevant work experience."
            }
        ],
        "response_template": "Thank you for your admissions-related query. The Admissions Office is here to help you through the application process."
    },

    "Placement": {
        "department": "Training & Placement Cell",
        "email": "placements@university.edu",
        "phone": "+91-1234-567002",
        "assigned_to": "Prof. Rajesh Kumar",
        "faqs": [
            {
                "question": "When does the placement season start?",
                "answer": "The campus placement season typically begins in August for final-year students. Pre-placement talks start in July. Register on the placement portal by June to be eligible."
            },
            {
                "question": "What companies visit the campus?",
                "answer": "Over 200 companies visit annually including TCS, Infosys, Wipro, Google, Microsoft, Amazon, Deloitte, and many more. The list varies each year based on industry demand."
            },
            {
                "question": "How do I register for placements?",
                "answer": "Login to the Placement Portal with your student credentials. Complete your profile, upload your resume, and ensure your academic records are up to date. Minimum 60% aggregate is required for placement eligibility."
            },
            {
                "question": "Are internships available?",
                "answer": "Yes, the placement cell facilitates summer internships (May-July) for pre-final year students and winter internships (December-January). Companies like Amazon, Goldman Sachs, and startups offer internship opportunities."
            },
            {
                "question": "What is the average placement package?",
                "answer": "The average placement package for the last academic year was Rs. 6.5 LPA. The highest package offered was Rs. 42 LPA (international) and Rs. 28 LPA (domestic). Packages vary by branch — CSE and IT typically receive higher offers."
            },
            {
                "question": "What is the minimum CGPA required for placements?",
                "answer": "The minimum eligibility is 6.0 CGPA with no active backlogs at the time of placement registration. Some top-tier companies set their own cutoffs (7.0-7.5 CGPA). Check the specific eligibility criteria listed in each company's job description on the portal."
            },
            {
                "question": "Can I sit for placements if I have backlogs?",
                "answer": "Students with active backlogs at the time of the placement drive are not eligible. However, if you clear your backlogs before the drive date, you can register. Students with cleared backlogs (no active ones) are eligible but some companies may have their own backlog policies."
            },
            {
                "question": "How do I prepare my resume for placements?",
                "answer": "The placement cell conducts resume-building workshops in June-July. Use the standard university resume template available on the portal. Include your projects, internships, technical skills, achievements, and certifications. Get your resume reviewed by the placement coordinator before uploading."
            },
            {
                "question": "What is the placement process for each company?",
                "answer": "The typical process is: Pre-Placement Talk (PPT) → Online Test (aptitude + technical) → Group Discussion (for some companies) → Technical Interview (1-2 rounds) → HR Interview → Offer Letter. The exact process varies by company and is shared before each drive."
            },
            {
                "question": "Is there a limit on how many companies I can apply to?",
                "answer": "You can apply to unlimited companies until you receive your first offer. Once you accept an offer (Category A/B/C), you may only sit for companies offering a higher salary category. Dream company option allows upgrading from Category B to Category A."
            },
            {
                "question": "What are the placement categories (A, B, C)?",
                "answer": "Category A: CTC above Rs. 10 LPA (dream companies). Category B: CTC between Rs. 5-10 LPA. Category C: CTC below Rs. 5 LPA. Once placed in a category, you can only appear for companies in a higher category. You can upgrade from C to B to A."
            },
            {
                "question": "Do you offer off-campus placement support?",
                "answer": "Yes, the placement cell shares off-campus job openings, referral opportunities, and walk-in drive details via the portal and email. We also have tie-ups with job portals like Naukri and LinkedIn for exclusive listings for our students."
            },
            {
                "question": "What kind of training is provided before placements?",
                "answer": "The placement cell runs a comprehensive training program from 5th semester onwards covering: aptitude and reasoning, verbal and written communication, group discussion skills, technical interview prep, mock interviews, soft skills, and personality development."
            },
            {
                "question": "Are there placement opportunities for MBA students?",
                "answer": "Yes, MBA placements are handled separately with a dedicated placement season starting in January. Top recruiters include Deloitte, KPMG, EY, HDFC, ICICI, Amazon, and Flipkart. Summer internship placements happen in November of the first year."
            },
            {
                "question": "How do I get a pre-placement offer (PPO)?",
                "answer": "PPOs are offered by companies where you completed your internship based on your performance. If you receive a PPO, inform the placement cell within 7 days. PPOs are treated as Category A placements. About 20-25% of placed students receive PPOs annually."
            },
            {
                "question": "What if I don't get placed during campus placements?",
                "answer": "The placement cell continues to facilitate opportunities until March for unplaced students. We arrange pool campus drives, off-campus referrals, and startup hiring events. Career counseling sessions are also offered to help refine your job search strategy."
            },
            {
                "question": "Can final year students do internships?",
                "answer": "Final year students can do internships only if it does not conflict with the academic schedule and placement season. Some companies offer 6-month internships with a PPO possibility. Get approval from your HOD and the placement coordinator before accepting any internship."
            },
            {
                "question": "What are the top recruiters for CSE students?",
                "answer": "Top CSE recruiters include Google, Microsoft, Amazon, Flipkart, Adobe, Samsung, Goldman Sachs, Morgan Stanley, TCS, Infosys, Wipro, Cognizant, Capgemini, Accenture, and Deloitte. Product-based companies typically recruit in August-October, service-based companies in November-January."
            },
            {
                "question": "What are the top recruiters for ECE and EE students?",
                "answer": "Top ECE/EE recruiters include Texas Instruments, Qualcomm, Intel, Samsung, Bosch, Siemens, Schneider Electric, ABB, L&T, Tata Power, BHEL, and ISRO. Core companies recruit in September-November, while IT companies also hire ECE/EE students for software roles."
            },
            {
                "question": "How do I prepare for aptitude tests?",
                "answer": "Practice on platforms like IndiaBix, PrepInsta, and GeeksforGeeks. The placement cell provides access to an online test platform with 500+ practice tests. Focus areas: quantitative aptitude, logical reasoning, verbal ability, and data interpretation. Start preparing at least 3 months before the season."
            },
            {
                "question": "Are there placement opportunities for non-engineering students?",
                "answer": "Yes, BBA/BCA/B.Com/B.Sc students have separate placement drives. Recruiters include banks (HDFC, ICICI, Axis), IT companies (TCS, Infosys for BCA), consulting firms, insurance companies, and retail chains. The average package for non-engineering is Rs. 3.5-4.5 LPA."
            },
            {
                "question": "What is the dress code for placement interviews?",
                "answer": "Formal attire is mandatory for all placement activities. Men: formal shirt, trousers, tie, and polished shoes. Women: formal shirt/blouse, trousers/formal skirt, and closed-toe shoes. Carry a folder with copies of your resume, ID card, and mark sheets."
            },
            {
                "question": "Can I participate in placements if I am in a 5-year integrated program?",
                "answer": "Yes, students in 5-year integrated programs (like Integrated M.Tech) are eligible for placements in their final year. They can participate in both B.Tech-level and M.Tech-level placement drives based on their preference and eligibility."
            },
            {
                "question": "What is the role of the placement coordinator?",
                "answer": "Each department has a student placement coordinator who acts as a liaison between students and the placement cell. They share drive notifications, coordinate interview schedules, collect student data, and resolve placement-related queries at the department level."
            },
            {
                "question": "How do I report an issue during the placement process?",
                "answer": "Report issues to your department placement coordinator or directly to the Training & Placement Cell via email at placements@university.edu. For urgent matters during an ongoing drive, contact the placement officer present at the venue. Complaints are addressed within 24 hours."
            },
            {
                "question": "Are government jobs and PSU recruitments facilitated?",
                "answer": "Yes, PSUs like ONGC, IOCL, NTPC, BHEL, and SAIL conduct campus recruitment for engineering students. The placement cell also shares notifications for UPSC, SSC, and state government exam registrations. A dedicated PSU preparation workshop is held in July."
            },
            {
                "question": "What certifications improve placement chances?",
                "answer": "Recommended certifications: AWS/Azure/GCP (cloud), Coursera/NPTEL courses (domain-specific), Google Analytics, Six Sigma, PMP (for MBA). Coding platforms like LeetCode, HackerRank, and CodeChef participation is valued by tech companies. The placement cell provides free vouchers for select certifications."
            },
            {
                "question": "Is there a startup incubation cell for students who want to start their own company?",
                "answer": "Yes, the university has an Entrepreneurship and Innovation Cell (EIC) that supports student startups. It provides mentorship, seed funding (up to Rs. 5 lakhs), co-working space, and connections to investors. Students opting for entrepreneurship can defer placements by one year."
            },
            {
                "question": "What is the placement policy for students with year gaps?",
                "answer": "Students with up to 1 year gap are eligible for all campus placements. For gaps beyond 1 year, eligibility depends on the recruiting company's policy. The placement cell informs students about each company's gap year policy in advance."
            },
            {
                "question": "How are placement statistics verified?",
                "answer": "All placement data is verified by the placement cell and audited by the Dean of Student Affairs. Offer letters are collected and verified. The annual placement report is published on the university website by March with company-wise and branch-wise breakdowns."
            },
            {
                "question": "Can I opt out of the placement process?",
                "answer": "Yes, submit a Placement Opt-Out Form to the placement cell before the season starts. Reasons can include higher studies, family business, or other career plans. You can re-register later, but priority is given to students who registered on time."
            },
            {
                "question": "What soft skills workshops are offered?",
                "answer": "The placement cell offers workshops on: email and business writing, presentation skills, body language and confidence building, teamwork and leadership, time management, and workplace etiquette. External trainers from corporate HR are invited for mock GD and interview sessions."
            },
            {
                "question": "How do I get an internship in my 2nd or 3rd year?",
                "answer": "Register on the placement portal and mark your year of study. Companies posting internships for 2nd/3rd year students are listed separately. You can also apply through the university's industry partnerships. Internship fairs are held in October and February each year."
            },
            {
                "question": "What is the highest package offered on campus?",
                "answer": "The highest domestic package last year was Rs. 28 LPA offered by a product-based tech company to a CSE student. The highest international package was Rs. 42 LPA. These figures are for the top offers — median offers provide a more realistic picture of typical placements."
            },
            {
                "question": "Do companies offer remote or work-from-home positions?",
                "answer": "Yes, several companies now offer hybrid or fully remote roles. These are clearly marked on the placement portal. Remote positions follow the same placement process. Some startups and IT companies specifically offer remote-first roles for tech positions."
            }
        ],
        "response_template": "Thank you for reaching out about placements. The Training & Placement Cell is committed to helping you build your career."
    },

    "Academic": {
        "department": "Academic Affairs Office",
        "email": "academics@university.edu",
        "phone": "+91-1234-567003",
        "assigned_to": "Dr. Meena Iyer",
        "faqs": [
            {
                "question": "How do I view my grades?",
                "answer": "Login to the Student Portal (student.university.edu) and navigate to 'Academic Records' > 'Grade Sheet'. Semester-wise grades are updated within 2 weeks after the exam results are declared."
            },
            {
                "question": "How do I apply for re-evaluation?",
                "answer": "Submit a re-evaluation request through the Student Portal within 15 days of result declaration. Pay the re-evaluation fee of Rs. 500 per subject. Results are typically updated within 30 days."
            },
            {
                "question": "What is the attendance requirement?",
                "answer": "A minimum of 75% attendance is mandatory for all courses. Students falling below 65% may be debarred from exams. Medical leave with valid certificates is considered separately."
            },
            {
                "question": "How do I change my elective subject?",
                "answer": "Elective changes are allowed within the first 2 weeks of the semester. Submit an Elective Change Form (available on the portal) signed by your faculty advisor and HOD."
            },
            {
                "question": "How is the CGPA calculated?",
                "answer": "CGPA is the weighted average of grade points across all semesters. Each course has credit hours as weight. Grade points: O=10, A+=9, A=8, B+=7, B=6, C=5, P=4, F=0. CGPA = Sum(credit x grade point) / Total credits. Percentage approximation = CGPA x 9.5."
            },
            {
                "question": "What happens if I fail a subject?",
                "answer": "If you fail (F grade) a subject, you must re-register for it in the next semester or appear in the supplementary exam. You can attempt a failed subject up to 3 times. The best grade obtained replaces the F grade in your transcript. Backlog subjects must be cleared before the final year."
            },
            {
                "question": "How do I apply for a supplementary exam?",
                "answer": "Login to the Student Portal, go to 'Examinations' > 'Supplementary Exam Registration'. Select the failed subject(s) and pay Rs. 1,000 per subject. Supplementary exams are held 4-6 weeks after regular results. Registration closes 2 weeks before the exam."
            },
            {
                "question": "Can I improve my grade in a passed subject?",
                "answer": "Yes, grade improvement is allowed for subjects where you scored below B grade. Apply through the portal during the improvement exam registration window. The higher of the two grades is retained. Improvement exams are held alongside supplementary exams."
            },
            {
                "question": "What is the academic probation policy?",
                "answer": "Students with SGPA below 4.0 in any semester are placed on academic probation. Probation students must meet their faculty advisor bi-weekly and attend mandatory remedial classes. If SGPA remains below 4.0 for two consecutive semesters, the student faces academic review by the Dean."
            },
            {
                "question": "How do I get my academic transcript?",
                "answer": "Apply for official transcripts through the Student Portal under 'Documents' > 'Transcript Request'. Cost: Rs. 500 per copy (regular, 7 working days) or Rs. 1,000 (express, 3 working days). Transcripts can be sent directly to other universities or employers upon request."
            },
            {
                "question": "What are the rules for academic integrity?",
                "answer": "Plagiarism, copying in exams, and submitting others' work as your own are serious offenses. First offense: F grade in the assignment/exam + written warning. Second offense: F grade in the course. Third offense: suspension for one semester. All cases are reviewed by the Academic Integrity Committee."
            },
            {
                "question": "How do I apply for a leave of absence?",
                "answer": "Submit a Leave of Absence application to your HOD with supporting documents (medical certificate, family emergency proof, etc.). Short leave (up to 2 weeks) is approved by the HOD. Semester-long leave requires Dean approval. Maximum leave period is 2 semesters."
            },
            {
                "question": "How do I register for courses each semester?",
                "answer": "Course registration opens 2 weeks before the semester starts on the Student Portal. Select your core courses (auto-assigned) and electives (choose from available options). Get approval from your faculty advisor. Late registration (with fine) is allowed for 1 week after classes begin."
            },
            {
                "question": "What elective courses are available?",
                "answer": "Each department offers 8-12 open electives and 6-8 department electives per semester. Cross-department electives (e.g., CSE student taking a Management elective) are encouraged. The complete elective catalog with descriptions and prerequisites is published on the academic portal before registration."
            },
            {
                "question": "How do I drop a course after registration?",
                "answer": "Course dropping is allowed within the first 3 weeks of the semester without penalty (W grade not recorded). After 3 weeks and before mid-semester, a W (Withdrawal) grade is recorded but does not affect CGPA. Dropping after mid-semester is not permitted except for medical reasons."
            },
            {
                "question": "Who is my faculty advisor and how do I contact them?",
                "answer": "Your faculty advisor is assigned at the start of your program and is listed on the Student Portal under 'My Profile' > 'Faculty Advisor'. Meet them during their office hours (listed on the department website) or email them directly. Advisor meetings are mandatory once per month."
            },
            {
                "question": "What is the process for changing my major or branch?",
                "answer": "Branch change is allowed after the first year for students with CGPA 8.0 or above. Apply through the portal in June. The transfer committee considers CGPA, seat availability, and student preference. Maximum 5% of seats in each branch are available for transfers."
            },
            {
                "question": "How do I apply for a minor degree or dual degree?",
                "answer": "Students with CGPA 7.5+ after the 2nd semester can apply for a minor degree in another discipline. This requires completing 20 additional credits (5-6 extra courses). Dual degree option is available for select B.Tech + M.Tech combinations, extending the program by 1 year."
            },
            {
                "question": "What is the semester examination pattern?",
                "answer": "Each course has: Continuous Assessment (30%) — assignments, quizzes, class participation; Mid-Semester Exam (20%) — 1.5 hour written exam; End-Semester Exam (50%) — 3 hour written exam. Lab courses have separate practical exam components. Some courses include project/presentation components."
            },
            {
                "question": "How do I get extra time or accommodations for exams?",
                "answer": "Students with documented disabilities or learning differences can apply for exam accommodations through the Disability Support Cell. Accommodations include extra time (30-50%), separate seating, scribe facility, and use of assistive technology. Apply at least 4 weeks before exams with medical documentation."
            },
            {
                "question": "What is the attendance shortage condonation process?",
                "answer": "If your attendance is between 65-75%, submit a condonation application to the HOD with valid reasons (medical, family emergency) and supporting documents. A condonation fee of Rs. 500 per subject applies. Below 65% attendance cannot be condoned and results in exam debarment."
            },
            {
                "question": "How do I apply for a project guide or thesis supervisor?",
                "answer": "For final year projects, a list of available faculty guides with their research areas is published on the department portal. Submit your top 3 preferences along with a brief project proposal. Faculty allocation is based on mutual interest, faculty load, and student CGPA."
            },
            {
                "question": "Can I do a semester exchange at another university?",
                "answer": "Yes, the university has exchange agreements with 15+ partner universities globally. Apply through the International Office in the 4th or 5th semester. Selection is based on CGPA (minimum 7.5), language proficiency, and statement of purpose. Credits earned abroad are transferred."
            },
            {
                "question": "What is the policy on late assignment submission?",
                "answer": "Late submissions are penalized: 1 day late = 10% deduction, 2 days = 20%, 3 days = 30%. Submissions beyond 3 days are not accepted unless you have prior approval from the instructor. Medical emergencies with documentation are exceptions — contact your instructor immediately."
            },
            {
                "question": "How do I access my course materials and lecture notes?",
                "answer": "Course materials are uploaded on the university LMS (Learning Management System) at lms.university.edu. Login with your student credentials. Each course has a dedicated page with lecture slides, notes, assignments, reference materials, and recorded lectures (if available)."
            },
            {
                "question": "What remedial classes are available for weak students?",
                "answer": "Remedial classes are offered for students scoring below C grade in core subjects. Classes are held on Saturdays by senior faculty. Topics include fundamental concept review, problem-solving practice, and exam preparation. Attendance in remedial classes is mandatory for probation students."
            },
            {
                "question": "How do I complain about unfair grading?",
                "answer": "First discuss with the course instructor directly. If unresolved, submit a formal grievance to the HOD within 7 days of grade publication. The department Grievance Committee reviews the case, may re-check the answer sheet, and gives a decision within 15 days. Further appeal can be made to the Dean."
            },
            {
                "question": "What is the maximum course load per semester?",
                "answer": "Standard course load is 20-22 credits per semester (5-6 courses). Students with CGPA above 8.5 can take up to 26 credits (1-2 extra courses) with advisor approval. Students on academic probation are limited to 18 credits. Summer term allows a maximum of 8 credits."
            },
            {
                "question": "Is there a summer term or fast-track option?",
                "answer": "Yes, a summer term (May-July) is available for clearing backlogs or taking additional courses. Maximum 2 courses (8 credits) can be taken. Summer term fees are charged separately (Rs. 5,000 per course). Registration opens in April."
            },
            {
                "question": "How do I get a bonafide certificate or enrollment verification?",
                "answer": "Apply through the Student Portal under 'Documents' > 'Bonafide Certificate'. It is generated within 2 working days and can be collected from the Academic Section (Admin Block, Room 105) or downloaded as a digitally signed PDF. No fee for the first copy; Rs. 100 for additional copies."
            },
            {
                "question": "What is the anti-plagiarism policy for assignments and projects?",
                "answer": "All assignments and projects are run through Turnitin plagiarism detection software. Similarity index must be below 25% for assignments and below 15% for thesis/dissertation. Reports exceeding these limits are flagged for review. Students are trained on proper citation and referencing during orientation."
            },
            {
                "question": "How do I contact my Head of Department?",
                "answer": "HOD contact details are listed on the department page of the university website. Office hours are typically 10 AM - 12 PM on working days. For urgent matters, email the HOD directly or visit the department office. Appointments can be booked through the department secretary."
            },
            {
                "question": "Can I audit a course without getting credit?",
                "answer": "Yes, you can audit courses from any department with the instructor's permission. Audited courses appear on your transcript with an 'AU' grade but do not count toward CGPA or credit requirements. Attendance requirements still apply. No exam is required for audited courses."
            },
            {
                "question": "What happens if I am detained due to low attendance?",
                "answer": "Detained students cannot appear for the end-semester exam in that subject. They must re-register for the course in the next semester and attend all classes. Detention is recorded on the internal portal. If detained in 3 or more subjects, the student is required to repeat the entire semester."
            },
            {
                "question": "How do I apply for a research assistantship?",
                "answer": "Research assistantships are available with faculty members who have funded projects. Check the 'Research Opportunities' section on the department portal or approach faculty directly. Stipend ranges from Rs. 8,000-15,000/month for postgraduate and Rs. 15,000-25,000/month for Ph.D students."
            },
            {
                "question": "What is the process for project submission and viva?",
                "answer": "Submit your final project report (hard copy + soft copy) to the department 2 weeks before the viva date. The report must follow the university format guidelines. Viva is conducted by an internal and external examiner panel. Presentation duration is 15-20 minutes followed by Q&A."
            },
            {
                "question": "How do I get my degree or provisional certificate after completing my course?",
                "answer": "Provisional certificates are issued within 30 days of final result declaration. Apply through the portal. Original degree certificates are awarded at the annual convocation ceremony (typically in November). If you cannot attend convocation, the degree can be sent by registered post upon request."
            }
        ],
        "response_template": "Thank you for your academic query. The Academic Affairs Office is here to support your learning journey."
    },

    "Fees": {
        "department": "Finance & Accounts",
        "email": "fees@university.edu",
        "phone": "+91-1234-567004",
        "assigned_to": "Mr. Anil Verma",
        "faqs": [
            {
                "question": "What is the fee structure?",
                "answer": "Fee structure varies by program. B.Tech: Rs. 1,50,000/year, MBA: Rs. 2,00,000/year, B.Sc: Rs. 75,000/year. Hostel fees are additional. Detailed breakdown is available on the fee portal."
            },
            {
                "question": "How do I pay fees online?",
                "answer": "Login to the Fee Portal (fees.university.edu), select the current semester, and pay via Net Banking, UPI, Credit/Debit Card, or Challan. Payment receipts are generated automatically."
            },
            {
                "question": "Are scholarships available?",
                "answer": "Yes, merit-based scholarships (top 10% students get 25-100% tuition waiver), need-based financial aid, and government scholarships (SC/ST/OBC) are available. Apply through the scholarship portal by August 31."
            },
            {
                "question": "What is the fee refund policy?",
                "answer": "Full refund (minus processing fee) if withdrawn before classes start. 75% refund within first 2 weeks. 50% refund within first month. No refund after one month of classes."
            }
        ],
        "response_template": "Thank you for your fee-related query. The Finance & Accounts department will assist you with all payment matters."
    },

    "Hostel": {
        "department": "Hostel Administration",
        "email": "hostel@university.edu",
        "phone": "+91-1234-567005",
        "assigned_to": "Dr. Sunita Reddy",
        "faqs": [
            {
                "question": "How do I apply for hostel accommodation?",
                "answer": "Apply through the Hostel Portal during the admission process or before the start of each academic year (deadline: June 15). Allotment is based on distance from campus and availability."
            },
            {
                "question": "What are the hostel rules?",
                "answer": "Entry closes at 9:30 PM (extendable to 11 PM with permission). Visitors allowed in common areas only. Ragging is strictly prohibited. Mess attendance is mandatory for residents."
            },
            {
                "question": "What are the hostel fees?",
                "answer": "Single room: Rs. 60,000/year, Shared room (2-seater): Rs. 40,000/year, Shared room (3-seater): Rs. 30,000/year. Mess charges: Rs. 3,000/month (paid semester-wise)."
            }
        ],
        "response_template": "Thank you for your hostel-related query. The Hostel Administration team will help you with accommodation matters."
    },

    "Library": {
        "department": "Central Library",
        "email": "library@university.edu",
        "phone": "+91-1234-567006",
        "assigned_to": "Ms. Kavita Nair",
        "faqs": [
            {
                "question": "What are the library timings?",
                "answer": "Monday-Friday: 8:00 AM - 10:00 PM, Saturday: 9:00 AM - 6:00 PM, Sunday: 10:00 AM - 4:00 PM. Extended hours during exam periods (until midnight)."
            },
            {
                "question": "How many books can I borrow?",
                "answer": "Undergraduates: 4 books for 14 days, Postgraduates: 6 books for 21 days, Research scholars: 8 books for 30 days. Late fee: Rs. 5/day/book."
            },
            {
                "question": "How do I access e-resources?",
                "answer": "Login to the Digital Library portal (library.university.edu) with your student ID. Access IEEE, Springer, Elsevier, and JSTOR databases. VPN access is available for off-campus usage."
            }
        ],
        "response_template": "Thank you for your library-related query. The Central Library team is here to support your research and reading needs."
    },

    "Examination": {
        "department": "Examination Cell",
        "email": "exams@university.edu",
        "phone": "+91-1234-567007",
        "assigned_to": "Prof. Vikram Singh",
        "faqs": [
            {
                "question": "When is the exam schedule released?",
                "answer": "Mid-semester exam schedule is released 2 weeks before exams (typically September and February). End-semester schedule is released 3 weeks prior (typically November and May)."
            },
            {
                "question": "How do I get my hall ticket?",
                "answer": "Hall tickets are available for download on the Student Portal 1 week before exams. Ensure your fees are cleared and attendance is above 75% to be eligible."
            },
            {
                "question": "What if I miss an exam?",
                "answer": "Apply for a supplementary exam within 7 days with valid documentation (medical certificate, etc.). Supplementary exams are held 4 weeks after the regular exam. A fee of Rs. 1,000/subject applies."
            }
        ],
        "response_template": "Thank you for your examination-related query. The Examination Cell will assist you with all exam-related matters."
    },

    "General": {
        "department": "Student Help Desk",
        "email": "helpdesk@university.edu",
        "phone": "+91-1234-567000",
        "assigned_to": "Student Services Team",
        "faqs": [
            {
                "question": "How do I contact the university?",
                "answer": "Visit the main campus reception or call +91-1234-567000. Email helpdesk@university.edu for general queries. Live chat is available on the university website during business hours."
            },
            {
                "question": "Where can I get my ID card?",
                "answer": "New ID cards are issued at the Student Services counter (Admin Block, Room 102) within 2 weeks of admission. For replacements, apply online and collect after 5 working days (Rs. 200 replacement fee)."
            }
        ],
        "response_template": "Thank you for reaching out. The Student Help Desk will connect you with the right department for your query."
    }
}


def get_categories():
    return list(KNOWLEDGE_BASE.keys())


def get_department_info(category):
    if category in KNOWLEDGE_BASE:
        kb = KNOWLEDGE_BASE[category]
        return {
            "department": kb["department"],
            "email": kb["email"],
            "phone": kb["phone"],
            "assigned_to": kb["assigned_to"]
        }
    return get_department_info("General")


def get_faqs(category):
    if category in KNOWLEDGE_BASE:
        return KNOWLEDGE_BASE[category]["faqs"]
    return KNOWLEDGE_BASE["General"]["faqs"]


def get_response_template(category):
    if category in KNOWLEDGE_BASE:
        return KNOWLEDGE_BASE[category]["response_template"]
    return KNOWLEDGE_BASE["General"]["response_template"]
