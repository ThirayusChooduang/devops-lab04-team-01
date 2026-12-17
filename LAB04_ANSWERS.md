# Lab 04 คำตอบกลุ่ม (ทีม <เลขกลุ่ม>)

## Q0 ตารางบทบาทของกลุ่ม

| สมาชิก | ชื่อ-นามสกุล | GitHub Username | บทบาท | ฟีเจอร์ / Branch | ผู้ Review |
|---|---|---|---|---|---|
| 1 | นาย ถิรายุส ชูดวง | ThirayusChooduang | Maintainer | modulo / feature/modulo | สมาชิก 2 |
| 2 | นางสาว ธนพร คงเอียด | thanapornkh-arch | Scribe | average / feature/average | สมาชิก 3 |
| 3 | นาย พงศภัค ณ สุพรรณ | pongsaphakn-byte | Tester | percent / feature/percent | สมาชิก 4 |
| 4 | นางสาว ร่มไทร หอยสังข์ | romsaih012-creat | Reviewer lead | maximum / feature/maximum | สมาชิก 1 |

## Q1.1 การเพิ่มเพื่อนเป็น Collaborator ต่างจากการให้เพื่อน Fork repository อย่างไร แบบใดเหมาะกับทีมภายในองค์กร

Collaborator คือการเชิญสมาชิกเข้ามาทำงานใน Repository เดียวกัน โดยสมาชิกสามารถเข้าถึงและแก้ไขงานได้ตามสิทธิ์ที่ได้รับ เช่น การสร้าง Branch การ Push และการเปิด Pull Request

Fork คือการคัดลอก Repository ต้นฉบับไปเป็น Repository ของตนเอง ทำให้สามารถพัฒนาโค้ดแยกจาก Repository หลักได้ และส่ง Pull Request กลับไปยัง Repository ต้นฉบับได้
สำหรับทีมภายในองค์กร การใช้ Collaborator เหมาะสมกว่า เพราะสมาชิกทุกคนทำงานร่วมกันใน Repository กลางเดียวกัน สามารถแบ่งหน้าที่ ตรวจสอบโค้ด และจัดการสิทธิ์การเข้าถึงได้สะดวก

## Q2.1 วางข้อความ Error ที่ได้ และอธิบายว่าทำไมทีม DevOps จึงห้าม Push ตรงเข้า main แม้ผู้ Push จะเป็นเจ้าของ Repository

remote: error: GH013: Repository rule violations found for refs/heads/main.
remote: - Changes must be made through a pull request.
! [remote rejected] main -> main (push declined due to repository rule violations)

ทีม DevOps ห้าม Push เข้า main โดยตรง เพราะต้องการให้ทุกการเปลี่ยนแปลงผ่าน Pull Request และได้รับการตรวจสอบจากสมาชิกในทีมก่อน เพื่อป้องกันโค้ดที่ผิดพลาดหรือยังไม่ผ่านการทดสอบเข้าสู่ Branch หลัก
แม้ผู้ Push จะเป็นเจ้าของ Repository ก็ควรปฏิบัติตามกฎเดียวกัน เพื่อให้เกิดมาตรฐานในการทำงาน ลดความเสี่ยง และสามารถตรวจสอบประวัติการเปลี่ยนแปลงย้อนหลังได้

## Q3.1 Pull Request ต่างจากการสั่ง git merge ในเครื่องตัวเองอย่างไร ระบุสิ่งที่ PR ให้ทีมแต่ git merge ไม่ให้ อย่างน้อย 2 ข้อ

Pull Request (PR) เป็นการเสนอให้รวมโค้ดจาก Branch หนึ่งเข้าอีก Branch หนึ่ง โดยเปิดโอกาสให้สมาชิกตรวจสอบโค้ดก่อนนำไปรวมกัน ส่วนคำสั่ง `git merge` เป็นคำสั่งที่ใช้รวมการเปลี่ยนแปลงของ Branch เข้าด้วยกันโดยตรง

สิ่งที่ Pull Request ให้ทีม แต่การใช้ git merge ในเครื่องอย่างเดียวไม่ได้ให้ ได้แก่
1. Code Review สมาชิกสามารถตรวจสอบโค้ดและแสดงความคิดเห็นในบรรทัดที่ต้องการแก้ไขได้
2. Approval และ Request changes ผู้ตรวจสามารถอนุมัติหรือขอให้ผู้เขียนแก้ไขก่อน Merge ได้
3. ประวัติการตรวจสอบ สามารถดูความคิดเห็น การแก้ไข และการอนุมัติย้อนหลังได้
4. การเชื่อมต่อ CI/CD สามารถรันชุดทดสอบอัตโนมัติก่อนอนุญาตให้ Merge ได้

## Q4.1 คัดลอก Comment ที่กลุ่มเขียนใน Review มา 2 ตัวอย่าง และบอกว่าผู้เขียนแก้อะไรตาม Comment นั้น

**ตัวอย่างที่ 1**
Comment: ฟังก์ชันควรมีการตรวจสอบกรณีที่ List ว่างด้วย เพราะหากไม่มีข้อมูลตัวเลข โปรแกรมจะไม่สามารถคำนวณค่าเฉลี่ยได้ ควรเพิ่มการแจ้ง ValueError และทดสอบกรณีดังกล่าวด้วย
การแก้ไข: ผู้เขียนเพิ่มการตรวจสอบ `len(numbers) == 0` และเพิ่ม Test โดยใช้ `assertRaises(ValueError)` เพื่อทดสอบกรณี List ว่าง

**ตัวอย่างที่ 2**
Comment: ควรเพิ่ม Test กรณีที่ตัวหารเป็นศูนย์ เนื่องจากเป็นกรณีผิดพลาดที่อาจทำให้โปรแกรมทำงานไม่ถูกต้อง ควรตรวจสอบให้โปรแกรมแจ้ง ValueError
การแก้ไข: ผู้เขียนเพิ่ม Test สำหรับกรณีตัวหารเป็นศูนย์ และตรวจสอบว่าโปรแกรมแจ้ง ValueError ตามที่กำหนด

## Q4.2 ผู้เขียน PR กด Approve PR ของตัวเองได้หรือไม่ ทำไม GitHub จึงออกแบบแบบนั้น

ผู้เขียน Pull Request ไม่สามารถใช้ Approval ของตนเองแทนการตรวจสอบจากสมาชิกคนอื่นได้ เนื่องจาก GitHub ออกแบบมาเพื่อให้เกิดการตรวจสอบโดยบุคคลอื่น (Peer Review) ช่วยลดความผิดพลาดจากการตรวจสอบงานของตนเอง และเพิ่มความน่าเชื่อถือก่อนนำโค้ดเข้าสู่ Branch หลัก

## Q5.1 ทำไมจึงเกิด Conflict ทั้งที่แต่ละคนเขียนฟังก์ชันคนละตัว ระบุบรรทัดที่ชนกัน

เกิด Merge Conflict เพราะสมาชิกหลายคนแก้ไขไฟล์เดียวกันในตำแหน่งเดียวกัน แม้ว่าจะพัฒนาฟังก์ชันคนละตัว แต่มีการเพิ่มฟังก์ชันต่อท้ายไฟล์ในตำแหน่งเดียวกัน และแก้ไขบรรทัด Import ในไฟล์ Test ทำให้ Git ไม่สามารถรวมการเปลี่ยนแปลงได้โดยอัตโนมัติ

บรรทัดที่เกิด Conflict ได้แก่
1. บรรทัด Import ในไฟล์ `test_calculator.py` เนื่องจากสมาชิกเพิ่มชื่อฟังก์ชันของตนเองในบรรทัดเดียวกัน
2. บริเวณท้ายไฟล์ `calculator.py` เนื่องจากสมาชิกเพิ่มฟังก์ชันใหม่ในตำแหน่งเดียวกัน
3. บริเวณท้ายไฟล์ `test_calculator.py` เนื่องจากสมาชิกเพิ่ม Test Function ในตำแหน่งเดียวกัน
วิธีแก้ไขคือเปรียบเทียบโค้ดของทั้งสอง Branch และเก็บฟังก์ชันของสมาชิกทุกคนไว้ให้ครบ จากนั้นลบเครื่องหมาย `<<<<<<<`, `=======` และ `>>>>>>>` ออก พร้อมตรวจสอบบรรทัด Import และ Test ให้ถูกต้อง

## Q5.2 ถ้าผู้แก้ Conflict เลือกเก็บแค่โค้ดของตนเองแล้ว Push ทีมจะรู้ได้อย่างไร และในสัปดาห์ที่ 5 CI จะช่วยจับปัญหานี้ได้อย่างไร

ทีมสามารถตรวจพบได้จากการตรวจสอบ Pull Request ในหน้า Files changed โดยเปรียบเทียบโค้ดก่อนและหลังการแก้ Conflict รวมถึงตรวจสอบประวัติ Commit และทดสอบโปรแกรม
ในสัปดาห์ที่ 5 ระบบ CI จะช่วยรัน Automated Tests ทุกครั้งที่มีการ Push หรือเปิด Pull Request หากผู้แก้ Conflict ลบโค้ดของสมาชิกคนอื่นออก อาจทำให้การ Import ฟังก์ชันหรือการทดสอบไม่ผ่าน ระบบ CI จะแจ้งผลล้มเหลวและป้องกันไม่ให้ Merge จนกว่าจะแก้ไขให้ผ่านตามเงื่อนไข

## Q5.3 เสนอวิธีทำงานที่ช่วยลด Conflict อย่างน้อย 2 วิธี (เชื่อมกับ Trunk-based Development ในสไลด์)

1. ใช้ Branch ที่มีอายุสั้น (Short-lived Branch) โดยสร้าง Branch เพื่อพัฒนาฟีเจอร์ขนาดเล็ก และรีบรวมกลับเข้า main ผ่าน Pull Request
2. ดึงการเปลี่ยนแปลงล่าสุดจาก main มาอัปเดต Branch ของตนเองอย่างสม่ำเสมอ เพื่อลดความแตกต่างของโค้ดระหว่างสมาชิก
3. แบ่งหน้าที่และขอบเขตการแก้ไขไฟล์ให้ชัดเจน เพื่อลดการแก้ไขบรรทัดเดียวกันพร้อมกัน
4. รวมโค้ดและทดสอบบ่อย ๆ แทนการพัฒนาทิ้งไว้นานแล้วค่อยรวมทีเดียว ซึ่งสอดคล้องกับแนวคิด Trunk-based Development

## Q6.1 วางผล git log --oneline --graph --all และ git shortlog -sn HEAD หลัง Merge PR ทั้งหมดและออก Release แล้ว

**ผล git log --oneline --graph --all**
9669025 (HEAD -> docs/answers, origin/docs/answers) Merge pull request #9 from ThirayusChooduang/thanapornkh-arch-patch-1
d885846 (origin/thanapornkh-arch-patch-1) Create LAB04_ANSWERS.md

kok@DESKTOP-SHJ1VOA UCRT64 /c/Devops/devops-lab04-team-01 (docs/answers)
$ git log --oneline --graph --all
*   af3d693 (origin/feature/average, feature/average) Merge branch 'docs/answers' of https://github.com/ThirayusChooduang/devops-lab04-team-01 into feature/average
|\
| *   9669025 (HEAD -> docs/answers, origin/docs/answers) Merge pull request #9 from ThirayusChooduang/thanapornkh-arch-patch-1
| |\
| | * d885846 (origin/thanapornkh-arch-patch-1) Create LAB04_ANSWERS.md
| |/
* | b143dc5 docs: เพิ่มคำตอบกลุ่ม Lab 04
* | 7496bd1 demo: เพิ่ม cube
* | f19921c demo: เพิ่ม square
|/
| * ed804cd (origin/docs/reflection-367402360066) docs: เพิ่ม reflection 367402360066
|/
| * 126de32 (origin/docs/reflection-367402360012) docs: update reflection name
| * c3b4d89 docs: add individual reflection
|/
| * e7eb951 (origin/docs/team-info) docs: เพิ่มข้อมูลทีมใน README
|/
*   6317e0b (origin/main, origin/docs/fix-pr-template, origin/HEAD, main, conflict-demo-a) Merge pull request #3 from ThirayusChooduang/feature/maximum
|\
| * 9aa387c test: add maximum function tests
| *   c661fb2 merge: resolve conflicts in maximum feature
| |\
| |/

**ผล git shortlog -sn HEAD**
     4  Thanaporn Khongiat
     3  unknown
     1  Pongsaphak
     1  Pongsaphak Na Suphan
     1  Thanaporn
     1  Thirayus Chooduang
     1  ThirayusChooduang
     1  romsaih012-create

## Q6.2 ในสัปดาห์ที่ 5 จะเพิ่ม GitHub Actions รันเทสต์ทุก PR และตั้ง Ruleset ข้อ Require status checks to pass ขั้นตอนใดในแล็บนี้ที่ CI จะทำแทนคนได้ และขั้นตอนใดที่ยังต้องใช้คน Review

**ขั้นตอนที่ CI สามารถทำแทนคนได้**
1. รัน Automated Tests เพื่อตรวจสอบว่าฟังก์ชันทำงานถูกต้องหรือไม่
2. ตรวจสอบว่าโค้ดใหม่ไม่ทำให้ Test เดิมล้มเหลว
3. ตรวจสอบคุณภาพโค้ดเบื้องต้น เช่น Lint และรูปแบบโค้ด หากมีการตั้งค่าเครื่องมือไว้
4. แจ้งผลการทดสอบผ่าน GitHub Actions และป้องกันการ Merge หาก Status Checks ไม่ผ่าน

**ขั้นตอนที่ยังต้องใช้คน Review**
1. ตรวจสอบว่าโค้ดอ่านง่ายและเหมาะสมกับการทำงานของระบบหรือไม่
2. พิจารณาความถูกต้องของแนวคิดและวิธีแก้ปัญหา
3. ตรวจสอบความปลอดภัยและความเหมาะสมของการออกแบบ
4. ให้ Comment, Request changes และ Approve Pull Request

# Lab 04 คำตอบกลุ่ม (ทีม <เลขกลุ่ม>)

## Q0 ตารางบทบาทของกลุ่ม

| สมาชิก | ชื่อ-นามสกุล | GitHub Username | บทบาท | ฟีเจอร์ / Branch | ผู้ Review |
|---|---|---|---|---|---|
| 1 | นาย ถิรายุส ชูดวง | ThirayusChooduang | Maintainer | modulo / feature/modulo | สมาชิก 2 |
| 2 | นางสาว ธนพร คงเอียด | thanapornkh-arch | Scribe | average / feature/average | สมาชิก 3 |
| 3 | นาย พงศภัค ณ สุพรรณ | pongsaphakn-byte | Tester | percent / feature/percent | สมาชิก 4 |
| 4 | นางสาว ร่มไทร หอยสังข์ | romsaih012-create | Reviewer lead | maximum / feature/maximum | สมาชิก 1 |

## Q1.1 การเพิ่มเพื่อนเป็น Collaborator ต่างจากการให้เพื่อน Fork repository อย่างไร แบบใดเหมาะกับทีมภายในองค์กร

Collaborator คือการเชิญสมาชิกเข้ามาทำงานใน Repository เดียวกัน โดยสมาชิกสามารถเข้าถึงและแก้ไขงานได้ตามสิทธิ์ที่ได้รับ เช่น การสร้าง Branch การ Push และการเปิด Pull Request

Fork คือการคัดลอก Repository ต้นฉบับไปเป็น Repository ของตนเอง ทำให้สามารถพัฒนาโค้ดแยกจาก Repository หลักได้ และส่ง Pull Request กลับไปยัง Repository ต้นฉบับได้

## Q2.1 วางข้อความ Error ที่ได้ และอธิบายว่าทำไมทีม DevOps จึงห้าม Push ตรงเข้า main แม้ผู้ Push จะเป็นเจ้าของ Repository

ข้อความ Error ตัวอย่างตามใบงาน:

remote: error: GH013: Repository rule violations found for refs/heads/main.
remote: - Changes must be made through a pull request.
! [remote rejected] main -> main (push declined due to repository rule violations)

ทีม DevOps ห้าม Push เข้า main โดยตรง เพราะต้องการให้ทุกการเปลี่ยนแปลงผ่าน Pull Request และได้รับการตรวจสอบจากสมาชิกในทีมก่อน เพื่อป้องกันโค้ดที่ผิดพลาดหรือยังไม่ผ่านการทดสอบเข้าสู่ Branch หลัก
แม้ผู้ Push จะเป็นเจ้าของ Repository ก็ควรปฏิบัติตามกฎเดียวกัน เพื่อให้เกิดมาตรฐานในการทำงาน ลดความเสี่ยง และสามารถตรวจสอบประวัติการเปลี่ยนแปลงย้อนหลังได้

## Q3.1 Pull Request ต่างจากการสั่ง git merge ในเครื่องตัวเองอย่างไร ระบุสิ่งที่ PR ให้ทีมแต่ git merge ไม่ให้ อย่างน้อย 2 ข้อ

Pull Request (PR) เป็นการเสนอให้รวมโค้ดจาก Branch หนึ่งเข้าอีก Branch หนึ่ง โดยเปิดโอกาสให้สมาชิกตรวจสอบโค้ดก่อนนำไปรวมกัน ส่วนคำสั่ง git merge เป็นคำสั่งที่ใช้รวมการเปลี่ยนแปลงของ Branch เข้าด้วยกันโดยตรง

สิ่งที่ Pull Request ให้ทีม แต่การใช้ git merge ในเครื่องอย่างเดียวไม่ได้ให้ ได้แก่
1.Code Review สมาชิกสามารถตรวจสอบโค้ดและแสดงความคิดเห็นในบรรทัดที่ต้องการแก้ไขได้
2.Approval และ Request changes ผู้ตรวจสามารถอนุมัติหรือขอให้ผู้เขียนแก้ไขก่อน Merge ได้
3.ประวัติการตรวจสอบ สามารถดูความคิดเห็น การแก้ไข และการอนุมัติย้อนหลังได้
4.การเชื่อมต่อ CI/CD สามารถรันชุดทดสอบอัตโนมัติก่อนอนุญาตให้ Merge ได้

## Q4.1 คัดลอก Comment ที่กลุ่มเขียนใน Review มา 2 ตัวอย่าง และบอกว่าผู้เขียนแก้อะไรตาม Comment นั้น

ตัวอย่างที่ 1
Comment: ฟังก์ชันควรมีการตรวจสอบกรณีที่ List ว่างด้วย เพราะหากไม่มีข้อมูลตัวเลข โปรแกรมจะไม่สามารถคำนวณค่าเฉลี่ยได้ ควรเพิ่มการแจ้ง ValueError และทดสอบกรณีดังกล่าวด้วย
การแก้ไข: ผู้เขียนเพิ่มการตรวจสอบ len(numbers) == 0 และเพิ่ม Test โดยใช้ assertRaises(ValueError) เพื่อทดสอบกรณี List ว่าง

ตัวอย่างที่ 2
Comment: ควรเพิ่ม Test กรณีที่ตัวหารเป็นศูนย์ เนื่องจากเป็นกรณีผิดพลาดที่อาจทำให้โปรแกรมทำงานไม่ถูกต้อง ควรตรวจสอบให้โปรแกรมแจ้ง ValueError
การแก้ไข: ผู้เขียนเพิ่ม Test สำหรับกรณีตัวหารเป็นศูนย์ และตรวจสอบว่าโปรแกรมแจ้ง ValueError ตามที่กำหนด


## Q4.2 ผู้เขียน PR กด Approve PR ของตัวเองได้หรือไม่ ทำไม GitHub จึงออกแบบแบบนั้น

ผู้เขียน Pull Request ไม่สามารถใช้ Approval ของตนเองแทนการตรวจสอบจากสมาชิกคนอื่นได้ เนื่องจาก GitHub ออกแบบมาเพื่อให้เกิดการตรวจสอบโดยบุคคลอื่น (Peer Review) ช่วยลดความผิดพลาดจากการตรวจสอบงานของตนเอง และเพิ่มความน่าเชื่อถือก่อนนำโค้ดเข้าสู่ Branch หลัก

## Q5.1 ทำไมจึงเกิด Conflict ทั้งที่แต่ละคนเขียนฟังก์ชันคนละตัว ระบุบรรทัดที่ชนกัน

เกิด Merge Conflict เพราะสมาชิกหลายคนแก้ไขไฟล์เดียวกันในตำแหน่งเดียวกัน แม้ว่าจะพัฒนาฟังก์ชันคนละตัว แต่มีการเพิ่มฟังก์ชันต่อท้ายไฟล์ในตำแหน่งเดียวกัน และแก้ไขบรรทัด Import ในไฟล์ Test ทำให้ Git ไม่สามารถรวมการเปลี่ยนแปลงได้โดยอัตโนมัติ
บรรทัดที่เกิด Conflict ได้แก่
บรรทัด Import ในไฟล์ test_calculator.py เนื่องจากสมาชิกเพิ่มชื่อฟังก์ชันของตนเองในบรรทัดเดียวกัน
บริเวณท้ายไฟล์ calculator.py เนื่องจากสมาชิกเพิ่มฟังก์ชันใหม่ในตำแหน่งเดียวกัน
บริเวณท้ายไฟล์ test_calculator.py เนื่องจากสมาชิกเพิ่ม Test Function ในตำแหน่งเดียวกัน
วิธีแก้ไขคือเปรียบเทียบโค้ดของทั้งสอง Branch และเก็บฟังก์ชันของสมาชิกทุกคนไว้ให้ครบ จากนั้นลบเครื่องหมาย <<<<<<<, ======= และ >>>>>>> ออก พร้อมตรวจสอบบรรทัด Import และ Test ให้ถูกต้อง

## Q5.2 ถ้าผู้แก้ Conflict เลือกเก็บแค่โค้ดของตนเองแล้ว Push ทีมจะรู้ได้อย่างไร และในสัปดาห์ที่ 5 CI จะช่วยจับปัญหานี้ได้อย่างไร

ทีมสามารถตรวจพบได้จากการตรวจสอบ Pull Request ในหน้า Files changed โดยเปรียบเทียบโค้ดก่อนและหลังการแก้ Conflict รวมถึงตรวจสอบประวัติ Commit และทดสอบโปรแกรม
ในสัปดาห์ที่ 5 ระบบ CI จะช่วยรัน Automated Tests ทุกครั้งที่มีการ Push หรือเปิด Pull Request หากผู้แก้ Conflict ลบโค้ดของสมาชิกคนอื่นออก อาจทำให้การ Import ฟังก์ชันหรือการทดสอบไม่ผ่าน ระบบ CI จะแจ้งผลล้มเหลวและป้องกันไม่ให้ Merge จนกว่าจะแก้ไขให้ผ่านตามเงื่อนไข

## Q5.3 เสนอวิธีทำงานที่ช่วยลด Conflict อย่างน้อย 2 วิธี (เชื่อมกับ Trunk-based Development ในสไลด์)

ใช้ Branch ที่มีอายุสั้น (Short-lived Branch) โดยสร้าง Branch เพื่อพัฒนาฟีเจอร์ขนาดเล็ก และรีบรวมกลับเข้า main ผ่าน Pull Request
ดึงการเปลี่ยนแปลงล่าสุดจาก main มาอัปเดต Branch ของตนเองอย่างสม่ำเสมอ เพื่อลดความแตกต่างของโค้ดระหว่างสมาชิก
แบ่งหน้าที่และขอบเขตการแก้ไขไฟล์ให้ชัดเจน เพื่อลดการแก้ไขบรรทัดเดียวกันพร้อมกัน
รวมโค้ดและทดสอบบ่อย ๆ แทนการพัฒนาทิ้งไว้นานแล้วค่อยรวมทีเดียว ซึ่งสอดคล้องกับแนวคิด Trunk-based Development

## Q6.1 วางผล git log --oneline --graph --all และ git shortlog -sn HEAD หลัง Merge PR ทั้งหมดและออก Release แล้ว

ผล git log --oneline --graph --all
* 7496bd1 (HEAD -> feature/average, origin/feature/average) demo: เพิ่ม cube
* f19921c demo: เพิ่ม square
*   6317e0b (origin/main, origin/HEAD, main, conflict-demo-a) Merge pull request #3 from ThirayusChooduang/feature/maximum
|\
| * 9aa387c (origin/feature/maximum) test: add maximum function tests
| *   c661fb2 merge: resolve conflicts in maximum feature
| |\
| |/
|/|
* |   03240df Merge pull request #4 from ThirayusChooduang/feature/percent
|\ \
| * | 415a885 (origin/feature/percent, feature/percent) test: เพิ่มเทสต์ percent กรณี list ว่าง
| * |   6ee1517 Merge branch 'main' into feature/percent
| |\ \
| |/ /
|/| |

ผล git shortlog -sn HEAD
     4  Thanaporn Khongiat
     3  unknown
     1  Pongsaphak
     1  Pongsaphak Na Suphan
     1  Thanaporn
     1  Thirayus Chooduang
     1  ThirayusChooduang
     1  romsaih012-create


## Q6.2 ในสัปดาห์ที่ 5 จะเพิ่ม GitHub Actions รันเทสต์ทุก PR และตั้ง Ruleset ข้อ Require status checks to pass ขั้นตอนใดในแล็บนี้ที่ CI จะทำแทนคนได้ และขั้นตอนใดที่ยังต้องใช้คน Review

ขั้นตอนที่ CI สามารถทำแทนคนได้
1.รัน Automated Tests เพื่อตรวจสอบว่าฟังก์ชันทำงานถูกต้องหรือไม่
2.ตรวจสอบว่าโค้ดใหม่ไม่ทำให้ Test เดิมล้มเหลว
3.ตรวจสอบคุณภาพโค้ดเบื้องต้น เช่น Lint และรูปแบบโค้ด หากมีการตั้งค่าเครื่องมือไว้
4.แจ้งผลการทดสอบผ่าน GitHub Actions และป้องกันการ Merge หาก Status Checks ไม่ผ่าน
ขั้นตอนที่ยังต้องใช้คน Review
1.ตรวจสอบว่าโค้ดอ่านง่ายและเหมาะสมกับการทำงานของระบบหรือไม่
2.พิจารณาความถูกต้องของแนวคิดและวิธีแก้ปัญหา
3.ตรวจสอบความปลอดภัยและความเหมาะสมของการออกแบบ
4.ให้ Comment, Request changes และ Approve Pull Request

