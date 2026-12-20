# Viva Q&A — Bhopal Water Supply Analytics

1. **Project ek line mein?** Bhopal ko roz 475 MLD paani kahan se aata
   hai, demand kitni hai, aur shortage risk kitna hai — public data se.
2. **MLD kya hai?** Million Litres per Day, roz ke paani ki ikai.
3. **4 source kaun se hain?** Kolar Dam 170, Narmada 170, Upper Lake
   115, Kerwa 20 MLD. Kul 475 MLD.
4. **Sabse badi finding?** Pipeline (Kolar+Narmada) 71.6% supply dete
   hain, local lakes sirf 28.4% — sheher bahar ke paani par nirbhar hai.
5. **Capacity aur peak demand?** Capacity 514 MLD, peak demand
   470 MLD — peak capacity ka 91.4%, headroom sirf 44 MLD.
6. **2030 wala number kya hai?** BMC ka projection: 541 MLD demand.
   Ye measured figure nahi, projection hai — data mein label hai.
   Aaj ki capacity se 27 MLD zyada hai.
7. **AMRUT-2.0 se kya hoga?** +61 MLD capacity, kul 575 MLD —
   2030 projection se 34 MLD upar.
8. **Baarish ka data kahan se?** IMD district rainfall normal
   (1951–2000, data.gov.in). Saal bhar 1,090 mm, monsoon (Jun–Sep)
   999 mm yani 91.7%.
9. **Normal rainfall matlab?** Lambe samay ka average — kisi ek saal
   ki asli baarish nahi. Isliye season pattern ke liye sahi hai,
   kisi khaas saal ke daave ke liye nahi.
10. **Upper Lake ka level?** Full Tank Level 1,666.8 ft, historic
    minimum 1,652 ft, 2026 reported 1,659.55 ft — usable range ka
    ~51%. Tab ~15% sheher alternate-day supply par tha.
11. **SQLite kyun, sirf CSV kyun nahi?** SQL se sawal-jawab aasan:
    share %, gap, season total — 10 queries `sql/queries.sql` mein
    hain, results `docs/sql-results.md` mein.
12. **Cleaning mein kya kiya?** Strip, duplicate check, numeric type
    check, 12 mahine poore hain ya nahi, aur har row mein source_url
    hona lazmi — bina source wali row par script fail ho jati hai.
13. **Pandas EDA mein kya banaya?** Derived CSVs: source share,
    monthly rainfall + cumulative, season summary, demand-vs-capacity
    ladder, lake position. Chart-ready data, koi naya number nahi.
14. **Excel mein formula kahan hain?** Summary sheet par headroom
    (=capacity−peak), 2030 gap, peak %; Supply sheet par share %;
    Rainfall sheet par SUM totals. Number badlo, hisaab khud badlega.
15. **Dashboard kahan hai?** Design lock hai (light white-teal),
    data model + 14 DAX measures taiyaar hain (`dashboard/` folder).
    Power BI mein jodna laptop sitting mein hoga — ye saaf likha hai,
    bana hua nahi dikhaya.
16. **Dashboard live kaise rahega?** Power BI scheduled refresh —
    CSV update hote hi dashboard update, "Last refreshed" date ke saath.
17. **Zone-wise data kyun nahi hai?** BMC/PHED ka verified zone data
    public mein nahi mila. Mock number daalna galat hota, isliye gap
    saaf likha hai.
18. **Data kitna bharosemand hai?** Supply/demand BMC ke bayaan hain
    (TOI/Free Press Journal reports), rainfall IMD normal hai. Har
    row mein source URL hai, koi bhi check kar sakta hai.
19. **Shortage risk Moderate kyun, High kyun nahi?** Aaj supply
    (475) average khapat (440) se zyada hai aur expansion approved
    hai; par peak margin patla (44 MLD) aur 2030 gap positive hai —
    isliye beech wala, amber.
20. **Aage kya jodoge?** Saal-dar-saal asli rainfall aur lake level
    series (IMD/MP WRD se), phir monsoon kamzor hone par lake kitna
    girta hai, iska correlation.
