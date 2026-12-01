"""Facts for the Allen L. Poucher, Jr., P.A. demo (RGWebD). Sources: ../notes.md (Google listing), ../web/ (poucherlaw.com via Wayback, 2025 copies; the live domain shows a hosting error page)."""
NAME='Allen L. Poucher, Jr., P.A.'; SHORT='Poucher Law'
LEGAL='The Law Office of Allen L. Poucher, Jr., P.A.'   # their site footer
ATTY='Allen L. Poucher, Jr.'                            # as their site writes it
BASE='https://rgwebd.github.io/poucherlaw-demo/'
SITE='https://poucherlaw.com/'
PHONE='(904) 389-2200'; TEL='tel:+19043892200'
EMAIL='admin@poucherlaw.com'                            # their site (footer + contact page)
ADDR1='2257 Riverside Ave'; CITY='Jacksonville'; REGION='FL'; ZIP='32204'; HOOD='Riverside'
LAT=30.3103758; LNG=-81.6856287
GMAPS='https://www.google.com/maps/place/Allen+L.+Poucher,+Jr.,+PA./@30.3103758,-81.6856287,17z/data=!3m1!4b1!4m6!3m5!1s0x88e5b77f4d375521:0xf6ad41df241041ae!8m2!3d30.3103758!4d-81.6856287!16s%2Fg%2F1tflsv8v'
DIRECTIONS='https://www.google.com/maps/dir/?api=1&destination=30.3103758,-81.6856287'
FB='https://www.facebook.com/poucherlaw/'; TW='https://twitter.com/PoucherLaw'   # linked in their site footer (2025 copy)
HOURS=[(1,'Monday','9 AM – 5 PM',540,1020),(2,'Tuesday','9 AM – 5 PM',540,1020),(3,'Wednesday','9 AM – 5 PM',540,1020),(4,'Thursday','9 AM – 5 PM',540,1020),(5,'Friday','Closed',None,None),(6,'Saturday','Closed',None,None),(0,'Sunday','Closed',None,None)]
FRIDAY='Please be advised that our law practice is closed on Fridays.'   # verbatim banner on their home page
CONSULT='Call to schedule your initial consultation, at no cost to you.'  # paraphrase of their contact page
CONSULT_SRC='“Call us at 904-389-2200 today to schedule your initial consultation with our experienced team, at no cost to you.”'
HOLISTIC='I utilize a holistic approach to Estate Planning, Elder Law, and Disability Law to identify and implement a family plan for you tailored to address you or your family’s particular circumstances.'  # verbatim; next sentences dropped (contain "best outcome")
ANSWERS='Working through legal matters can be exhausting. You may have many questions, but not know where to find the answers. At Poucher Law, we work closely with clients to help them find the answers they need.'
# Practice-area groups exactly as their Practice Areas page lists them (+ Social Security Disability and real estate closings from their home page)
GROUPS=[
 ('elder','Elder Law','heart',['Elder Law Documents','Long Term Care Planning and Guidance','Estate Planning','Medicaid Planning and Qualifications','Veteran Benefits and Qualifications'],
  'Elder law planning includes documents, Medicaid planning and qualification, VA Benefits planning and qualification and long term care planning.'),
 ('estate','Estate Planning, Probate & Guardianship','scroll',['Early Estate Planning','Transitional Estate Planning','Guardianship and Disabilities','Special Needs and Disabilities Trusts','Wills, Trusts, Advanced Directives and Comprehensive Estate Planning','Probate of Estates'],
  'Estate planning can include early or transitional planning to help you and your family. It includes wills, trusts and advanced directives.'),
 ('disability','Disability Litigation','shield',['Veterans Benefits Appeals','Medicaid Application and Appeals (fair hearing)','Social Security Disability'],None),
 ('realestate','Real Estate','home',['Real estate closings','Real Estate Litigation and Clearing of Title','Eminent Domain','Investor Representation'],None),
]
# Signature: "The river road". Stops along a life, each mapped to areas from their own site.
STOPS=[
 ('early','Planning ahead','While things are calm','oak',['Early Estate Planning','Wills, Trusts, Advanced Directives'],
  'Putting wills, trusts and advance directives in place before they are needed, so your family has your instructions in writing.',
  'Estate planning can include early or transitional planning to help you and your family. It includes wills, trusts and advanced directives.','Home page'),
 ('care','Planning for care','A health change, or long-term care ahead','heart',['Elder Law Documents','Long Term Care Planning and Guidance','Medicaid Planning and Qualifications'],
  'Help organizing elder law documents, long-term care plans and Medicaid planning and qualification.',
  'Elder law planning includes documents, Medicaid planning and qualification, VA Benefits planning and qualification and long term care planning.','Home page'),
 ('veterans','Veterans & families','You or a spouse served','flag',['VA Benefits Planning','Veterans Benefits Appeals'],
  'Allen L. Poucher, Jr. is accredited by the VA to represent veterans, surviving spouses and their families in VA benefits matters.',
  'He is accredited to practice before the Department of Veteran Affairs in all matters concerning Veteran Benefits.','Veterans Services page'),
 ('guardian','Protecting someone','A loved one can’t decide alone','shield',['Guardianship and Disabilities','Special Needs and Disabilities Trusts','Social Security Disability'],
  'Guardianships, special needs and disability trusts, and Social Security Disability matters for family members who need support.',None,None),
 ('probate','After a loss','Settling a loved one’s estate','scroll',['Probate of Estates','Probate & Guardianship'],
  'Guiding families through the probate of a loved one’s estate.',
  'We know the loss of a loved one is hard.','Home page'),
 ('property','Property & title','A closing, a title problem, a taking','home',['Real estate closings','Clearing of Title','Eminent Domain'],
  'Real estate closings, real estate litigation and clearing of title, eminent domain and investor representation.',None,None),
]
# "Start with a list" (his bio, Meet Our Team page). Items paraphrase the questions in that paragraph.
CHECK=[
 ('assets','A list of your assets','Start here, as his bio suggests.'),
 ('liab','Then your liabilities','Mortgages, loans, anything owed.'),
 ('policies','Your benefits policies and the purpose of each','Private or government based.'),
 ('medicare','Any Medicare supplement you’ve bought',''),
 ('employer','What you’re entitled to from a past employer','Pensions, retiree benefits.'),
 ('va','Military service details','Do you or your family qualify for VA benefits and healthcare?'),
 ('directives','Existing advance directives','Living Will, Healthcare Surrogate, Power of Attorney.'),
]
LISTQ='Start with a list of your assets, then your liabilities. By doing this, you can be proactive rather than reactive, and in the process, plan your future and save a lot of money and unnecessary stress.'
# Bio, verbatim from their Meet Our Team page. Omitted: "My firm has helped thousands…" (unverifiable) and the two "certified" lines (we use the site's own "accredited by the VA" wording instead).
BIO=[
 ('Why I chose elder law',['In the mid 1990’s, a close friend and mentor developed diabetes which required frequent surgical procedures. I urged him to create his Advance Directives, such as a Living Will and the appointment of a Healthcare Surrogate and Power of Attorney. These are legal documents that express your wishes concerning medical treatment and appoint a surrogate for medical decisions and Power of Attorney for financial affairs in case you become incapacitated. Despite my pleas, he kept putting it off.  Then, the evening after an operation, he suffered a stroke and went eight minutes without oxygen, leading to brain damage and his deterioration into a permanent vegetative state.',
   'Because he had no Advance Directives and no identification of a pre-need guardian, there were no instructions explaining his desires to the medical staff to stop the machines that would keep him alive for the next 2 1/2 years with no brain function. I know that my friend would not have wanted that. He would not have had to go through that if he had followed through with his Advance Directives.',
   'This experience convinced me to begin focusing my law practice on estate planning and elder law, probate and guardianships to help keep others from going through the same misery that my friend suffered through.']),
 ('Organizing your estate and long term care plan',['I also witnessed my own family members struggle with life insurance and disability policies when a loved one very close to me became ill. When it was time for the insurance companies to pay benefits, they passed responsibility from one to the other. Working through all of that led me to understand just how difficult the coordination of benefits and policies can be for families at an already stressful time. When is a policy supposed to pay? What are the triggering events that allow you to receive the benefits?',
   'Part of my role as an elder law attorney is to help families organize their estate and long term care planning. I urge everyone to write down their benefits policies and the purposes of each, whether it is private or government based. For example, have you bought a Medicare supplement? What are you entitled to receive from a past employer? Are you a veteran and do your family members qualify for VA benefits and healthcare? Start with a list of your assets, then your liabilities. By doing this, you can be proactive rather than reactive, and in the process, plan your future and save a lot of money and unnecessary stress.']),
 ('My goal',['I am here to assist individuals with moving into their retirement years with financial certainty and the dignity of self determination. I have been in the Riverside area of Jacksonville for more than seventeen years, focusing my practice in the areas of Estate and Medicaid planning, Elder Law, Veterans benefits, probate, guardianships and real estate transactions. …']),
 ('Qualifications',['Over the last 17 years, I have undertaken extensive research and study into the changes in Medicaid qualification, SSI and Social Security Disability qualifications, VA Benefits and I am proficient in the use of Special Needs Trusts to help victims of developmental disability and catastrophic events. …']),
]
EDU=['Juris Doctor: University of Florida, Gainesville, Florida','Bachelor of Science: University of Southern California, Los Angeles, California']
MEMBER=['Member of the Real Property Section of the Florida Bar','Probate and Trust Section of the Florida Bar','Member of the Special Needs Trust Section of the Florida Bar','Member of the Elder Law Section of the Florida Bar','Accredited by the VA to represent veterans, surviving spouses and their families (Veterans Services page)','Associate member, Duval County Chapter of Vietnam Veterans Association (Veterans Services page)']
STAFF=[('Elizabeth A. Schlossberg','Paralegal','“Call me Liz!” In the legal field for over 35 years, per her bio on the firm’s site.'),
       ('Sara Schlossberg','Administrative Assistant to the Firm','Manages the front desk and is usually the first person you’ll speak with when you call or visit.')]
VA_PAYS=['Pension','Funeral and burial costs','Mortgage, if you default on a VA loan','Retrofitting your home if you are disabled','Education, through earning credits as you serve','Supplemental care or funds for those that are disabled']
VA_INTRO='Many of those who risked their lives for our country, and even those who served but didn’t see the battlefield, are not getting all of the benefits they are entitled to.'
VA_ACC='Allen L. Poucher, Jr., Esquire is accredited by the Veteran Administration to represent veterans, surviving spouses and their families. He is accredited to practice before the Department of Veteran Affairs in all matters concerning Veteran Benefits.'
VA_CLOSE='We encourage you to talk to us about whether you qualify for any of these. You have earned the right by serving your country.'
# Google review excerpts (truncated where Google truncated). stars=None where not recorded.
REVIEWS=[('Cynthia B','Allen and his staff helped us with the acquisition of a family property following the death of a parent and we were impressed with how smoothly and professionally the transaction went. Allen and Sarah guided us throughout the legal process …',5,'5 years ago'),
 ('Selena Holland','… He was very thorough, comprehensive and empathetic while preparing our family estate. If there is anything that you may have questions about, He is always …',5,'3 years ago'),
 ('Holly McKay','When my 89 year old aunt passed away just weeks before closing on her out-of-state co-op, my family didn’t know what to do but Attorney Allen Poucher DID! …',5,'3 years ago'),
 ('Michael H.','I was directed to Mr Poucher from the Veterans Administration website. At our meeting I provided him with all of my VA medical records as well as private treatment records to support my claim. …',None,'2 years ago (edited)')]
ATTRS=['Wheelchair-accessible entrance','Wheelchair-accessible parking lot','Wheelchair-accessible restroom']
DISCLAIMER='The hiring of a lawyer is an important decision that should not be based solely upon advertisements. Before you decide, ask us to send you free written information about our qualifications and experience.'
NOTADVICE='The information on this website is for general information only and is not legal advice. Contacting the firm through this website, by email or by phone does not create an attorney-client relationship. Please don’t send confidential information until you have spoken with an attorney.'
