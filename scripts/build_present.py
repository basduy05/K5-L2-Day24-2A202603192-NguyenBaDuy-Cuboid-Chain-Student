"""Build the required five-slide PDF from verified report evidence; no raster images.

Refresh evidence first with scripts/sync_report_evidence.py. Requires reportlab and
a TrueType font supporting Vietnamese (Arial on Windows or DejaVu Sans on Linux).
"""
import argparse
import csv
import json
from pathlib import Path
import re
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph, Table, TableStyle

ROOT = Path(__file__).resolve().parents[1]
W, H = 1280, 720
NAVY, TEAL, RED = '#142238', '#087f8c', '#b82332'


def readable(text):
    text = re.sub(r'(?<=[à-ỹÀ-Ỹ])(?=\d)', ' ', text)
    text = re.sub(r'(\d)(?=(?:cờ|hộp|điểm|frame|camera|phần|lỗi|dòng|E[1-8]\b))', r'\1 ', text)
    text = re.sub(r'\b(\d+(?:\.\d+)?)m\b', r'\1 m', text)
    for term in ['QC', 'NA', 'BD', 'DC', 'MH']:
        text = re.sub(r'\b' + term + r'(?=\d)', term + ' ', text)
    return text.replace('nguồnT', 'nguồn T').replace('mẫu64', 'mẫu 64').replace('ca4130', 'ca 4130')


def font_path(custom, bold=False):
    candidates = [custom] if custom else [Path('C:/Windows/Fonts/arialbd.ttf' if bold else 'C:/Windows/Fonts/arial.ttf'),
        Path('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')]
    return next((p for p in candidates if p and p.exists()), None)


class Deck:
    def __init__(self, path, source):
        self.pdf = canvas.Canvas(str(path), pagesize=(W, H), invariant=1)
        self.pdf.setTitle('Day 24 - ai20k - Cuboid Chain')
        self.pdf.setAuthor('ai20k')
        self.source = source
        self.page = 0

    def paragraph(self, text, x, top, width, size=15, bold=False, color=NAVY):
        style = ParagraphStyle('p', fontName='VN-Bold' if bold else 'VN', fontSize=size,
                               leading=size*1.4, textColor=colors.HexColor(color))
        item = Paragraph(readable(text), style)
        _, height = item.wrap(width, H)
        if top + height > H - 42:
            raise ValueError(f'Text overflow on slide {self.page}: {text[:65]}')
        item.drawOn(self.pdf, x, H-top-height)
        return height

    def start(self, title, subtitle):
        if self.page:
            self.pdf.showPage()
        self.page += 1
        c = self.pdf
        c.setFillColor(colors.HexColor('#f5f7fa')); c.rect(0, 0, W, H, fill=1, stroke=0)
        c.setFillColor(colors.HexColor(NAVY)); c.rect(0, H-104, W, 104, fill=1, stroke=0)
        self.paragraph(title, 44, 22, 1120, 25, True, '#ffffff')
        self.paragraph(subtitle, 44, 65, 1120, 12.5, color='#c5d4e7')
        c.setFont('VN', 10); c.setFillColor(colors.HexColor('#516176'))
        c.drawString(44, 19, 'K5-L2 | Day 24 | ai20k | sequence_04 | 11/12/2026')
        c.drawRightString(W-44, 19, f'{self.page}/5 | Đầu vào {self.source[:7]}')

    def table(self, headers, rows, x, top, widths, size=12):
        regular = ParagraphStyle('cell', fontName='VN', fontSize=size, leading=size*1.35)
        heading = ParagraphStyle('head', parent=regular, fontName='VN-Bold', textColor=colors.white)
        cells = [[Paragraph(escape(readable(str(v))), heading) for v in headers]]
        cells += [[Paragraph(escape(readable(str(v))), regular) for v in row] for row in rows]
        table = Table(cells, colWidths=widths, hAlign='LEFT')
        table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor(NAVY)),
            ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#eaf0f5')]),
            ('VALIGN',(0,0),(-1,-1),'MIDDLE'),('GRID',(0,0),(-1,-1),.4,colors.HexColor('#c6d1dd')),
            ('LEFTPADDING',(0,0),(-1,-1),10),('RIGHTPADDING',(0,0),(-1,-1),10),
            ('TOPPADDING',(0,0),(-1,-1),10),('BOTTOMPADDING',(0,0),(-1,-1),10)]))
        width, height = table.wrap(W, H)
        if top+height > H-42:
            raise ValueError(f'Table overflow on slide {self.page}')
        table.drawOn(self.pdf, x, H-top-height)
        return height

    def box(self, title, paragraphs, x, top, width, height, accent=TEAL, size=14):
        c=self.pdf
        c.setFillColor(colors.white); c.setStrokeColor(colors.HexColor('#d4dde7'))
        c.roundRect(x,H-top-height,width,height,8,fill=1,stroke=1)
        c.setFillColor(colors.HexColor(accent)); c.rect(x,H-top-height,5,height,fill=1,stroke=0)
        y=top+17
        y += self.paragraph(title,x+20,y,width-40,17,True,accent)+12
        for body in paragraphs:
            y += self.paragraph(body,x+20,y,width-40,size)+9
        if y > top+height+2:
            raise ValueError(f'Box overflow on slide {self.page}: {title}')

    def chart(self, title, labels, values, x, top, width, height, maximum, suffix=''):
        self.paragraph(title,x,top,width,16,True)
        c=self.pdf; bottom=H-top-height+34; plot_height=height-95
        c.setStrokeColor(colors.HexColor('#b5c3d2')); c.line(x+32,bottom,x+width-8,bottom)
        step=(width-44)/len(values)
        for i,(label,value) in enumerate(zip(labels,values)):
            bx=x+40+i*step; bh=value/maximum*plot_height
            c.setFillColor(colors.HexColor(TEAL if i%2==0 else '#3b6fcc'))
            c.rect(bx,bottom,step*.58,bh,fill=1,stroke=0)
            c.setFont('VN-Bold',13); c.setFillColor(colors.HexColor(NAVY))
            c.drawCentredString(bx+step*.29,bottom+bh+10,f'{value:.1f}{suffix}' if suffix else str(int(value)))
            c.setFont('VN',11); c.drawCentredString(bx+step*.29,bottom-22,label)


def build(evidence, path):
    e=json.loads(evidence.read_text(encoding='utf-8'))
    parts=['L1','L2','L3','L4'];roles=['NA','BD','DC','MH'];cost=e['costs_r1']
    r1,r2=[e['script_metrics'][f'round_{n}'] for n in [1,2]]
    deck=Deck(path,e['base_commit'])
    deck.start('1. Dây chuyền 4 người và chi phí sửa vòng 1',
               '24 frame, mỗi phần 6 frame | Tác giả giữ nguyên; K1/K2 đổi chỗ ở vòng 2')
    turns1=['BD → DC','DC → MH','MH → NA','NA → BD']
    turns2=['DC → BD','MH → DC','NA → MH','BD → NA']
    data=[[f'{p} / {role}',turns1[i],turns2[i],f"{cost[p]['initial']} → {cost[p]['final']}",
           f"{cost[p]['cost']:.1f}",f"{cost[p]['saving']*100:.1f}%"] for i,(p,role) in enumerate(zip(parts,roles))]
    deck.table(['Phần / T','K1 → K2 V1','K1 → K2 V2','r0 → r1_K2','Chi phí','Tiết kiệm'],data,44,142,[110,132,132,123,100,110],11.5)
    deck.chart('Tiết kiệm so với vẽ từ đầu',[p for p in parts],[cost[p]['saving']*100 for p in parts],810,142,420,260,100,'%')
    total_cost=sum(v['cost'] for v in cost.values());total_final=sum(v['final'] for v in cost.values())
    deck.box('Đo công sửa theo công thức của lab',[
        f"r0 có {sum(v['initial'] for v in cost.values())} hộp; cuối vòng 1 có {total_final} hộp. Chi phí sửa {total_cost:.1f}/{total_final}; tiết kiệm tổng {(1-total_cost/total_final)*100:.1f}%.",
        'Chi phí = 0.3 × xóa + 1 × thêm + 0.5 × sửa; không phải thời gian đo bằng đồng hồ.',
        'Hai vòng đã có đủ snapshot. Nguồn các lượt kiểm hỗ trợ được ghi trong review_provenance.md; không coi là các lượt kiểm độc lập của những người khác nhau.'
    ],44,430,1192,220)

    deck.start('2. Guideline v0 → v1 và điểm yếu vòng 1',
               '5 CR đã duyệt theo xác nhận Labcoach do NA thông báo | Changelog giữ đúng de_xuat_id')
    changes=[['CR-01','R-SEQ04-03','Đo nền sát vật, tách sân/đường','4098/4102: vòng 4 m lệch0.540/0.356 m; vòng0.4 m chỉ0.092/0.090 m'],
             ['CR-02','R-SEQ04-07','Chiếu cụm điểm hộp mới sang view thứ hai','4677 từng nằm trên cột; dịch tâm khoảng3.97 m'],
             ['CR-03','R-SEQ04-05','Quét che khuất trên7 camera','K2 L3 ghi24 E8; K1 L4 ghi20 E8 ở vòng1'],
             ['CR-04','R-SEQ04-06','Ghi giả thiết nền và bất định chiều sâu','4679:0 điểm thân người, chiều sâu±1.3 m;4 E5 L4 còn chờ'],
             ['CR-05','R-SEQ04-07','Chỉ loại ego sau xác minh','Không xóa mọi hộp gần gốc chỉ dựa vào khoảng cách']]
    deck.table(['CR','Rule ID','Quy tắc v1','Bằng chứng'],changes,44,139,[100,175,350,567],11.5)
    deck.box('Cơ sở hành động cải thiện',[
        'Lỗi nguồn T vòng1: NA7/94, BD2/130, DC4/65, MH3/60. Tập trung vào thao tác và bằng chứng; không xếp hạng người kiểm.',
        'NA áp dụng quét7 camera/6 frame, kiểm cụm điểm hộp mới và đo nền sát vật. Duyệt quy tắc không tự đóng ca nhãn chờ phân xử.'
    ],44,475,1192,175)

    deck.start('3. Sprint script: 6 luật và số đo hai vòng',
               'Đối chiếu cờ với audit trên8 đầu vào T/K1 mỗi vòng; không đo recall trên bản K2 đã sửa')
    data=[['Cờ đầu vào',r1['co'],r2['co']],['Khóa lỗi audit so được',r1['audit_so_duoc'],r2['audit_so_duoc']],
          ['Cờ khớp audit',r1['khop'],r2['khop']],['Recall','43/112 = 38.39%','1/3 = 33.33%'],
          ['Precision tối thiểu','43/211 = 20.38%','1/21 = 4.76%'],['Dòng E5 ngoài mẫu','20','9 (có lặp vật giữa lượt)']]
    deck.table(['Chỉ số','Vòng 1','Vòng 2'],data,44,140,[245,205,242],12)
    deck.chart('Số cờ trên đầu vào T/K1',['Vòng 1','Vòng 2'],[r1['co'],r2['co']],800,148,430,265,250)
    deck.box('Tên luật đúng theo checks.py và giới hạn',[
        ', '.join(e['rule_names'])+'.',
        f"Số cờ giảm {(1-r2['co']/r1['co'])*100:.2f}% giữa hai bộ đầu vào. Đây không phải accuracy hoặc bằng chứng riêng về tác động nhân quả của cổng QC.",
        'R_YAW chỉ kiểm trục, không bắt ngược đầu180°.20 cờ vòng2 chưa khớp audit không tự là cờ nhầm. Trên4 K2 cuối:10 cờ,5 giữ có giải trình,2 chưa xác minh thành lỗi,3 chờ phân xử.'
    ],44,455,1192,195,size=13.5)

    deck.start('4. Cải thiện cá nhân và quyết định QC5',
               'Mức đạt theo lỗi nguồn T/10 hộp trong audit | Kết quả này không thay nghiệm thu toàn lô')
    data=[]
    for role in roles:
        m=e['author_metrics'][role]
        data.append([role,f"{m['rate_r1']:.3f}",f"≤{m['goal']:.2f}"+(' *' if role!='NA' else ''),
                     f"{m['errors_r2']}/{m['boxes_r2']}",f"{m['achievement']*100:.0f}%"+(' *' if role!='NA' else '')])
    deck.table(['Vai','V1: lỗi/10','Mục tiêu','V2: lỗi/hộp','Mức đạt'],data,44,145,[90,135,135,135,160],12)
    deck.box('REWORK',[
        f"QC ghi {e['qc']['rows']} hộp mẫu,16/phần; quét {e['qc']['unique_frames']} frame.",
        'Còn4 E5 L4:1 nang ở s04f54 và3 chinh ở s04f56/s04f59. Một E5 nang đã xác minh đủ buộc Rework.',
        'Mẫu64 hộp đạt không chứng minh toàn lô được Release.'
    ],745,145,491,250,accent=RED,size=13.5)
    deck.box('Cách đọc mức cải thiện',[
        'NA:7/94×10 → 0/101×10, mục tiêu≤0.40, mức đạt1.00 theo audit. Không có lỗi nguồnT mới được ghi không có nghĩa không còn lỗi PL hoặc vật thiếu.',
        '* Ba mục tiêu BD/DC/MH là đề xuất trong v0, chưa có xác nhận riêng. Mức100% ở bảng là kết quả nếu dùng các mục tiêu đó; không tự chốt điểm7/7 của Coach.',
        'Các lượt kiểm hỗ trợ đã khai báo trong provenance. Các ca gate4130/4876/4241 và LOW_VISIBILITY L3/4694 còn chờ; hạn ngạch frame khó do Coach chỉ định chưa được xác nhận.'
    ],44,430,1192,220,size=13.5)

    deck.start('5. Trạng thái Gold và việc cần làm tiếp',
               'Chưa có bảng Gold Coach công bố | Giữ số đo nội bộ riêng với điểm/F1 so Gold')
    data=[]
    for p in parts:
        s=e['snapshot_stats'][f'r2_{p}_K2.csv']
        n=sum(f['lat']==p for f in e['final_flags'])
        data.append([p,f"{s['total']} / {s['within_50m']}",str(n),'Chờ Coach'])
    deck.table(['Bản K2','Tổng / trong50m','Cờ cuối','Gold'],data,44,145,[140,210,145,170],12)
    deck.box('357 hộp,354 trong50m',[
        '4 K2 khớp hash trong decision.md. Mẫu QC64 hộp, có đủ5 lớp và cả hai dải khoảng cách.',
        '10 cờ cuối không đồng nghĩa10 lỗi. L4 vẫn4 E5 chưa chốt tâm3D; cần xử lý và QC lại trước Release.'
    ],770,145,466,240,size=13.5)
    deck.box('Bài học có bằng chứng và bước tiếp theo',[
        f"Đã ghi nhận sửa {e['recorded_E1_fixes']['total']} ca E1 nặng:7 trong audit vòng1 (gồm L1/4129),2 trong audit vòng2 và1 ở lượt T L4 vòng2. Đây không phải số lỗi còn lại khi so Gold.",
        'Quét frame phát hiện4 vật thiếu mà mẫu cuboid không thể chứa. Không thay tâm người bằng cụm điểm nền/hàng rào chỉ để đủ số hộp.',
        'Chờ Coach phân xử các ca nhãn và công bố Gold trên cùng bộ K2 khóa. NA đã báo nộp LMS; Exit Ticket có bản local nhưng chưa xác nhận nộp riêng.'
    ],44,430,1192,220,size=13.5)
    assert deck.page==5
    deck.pdf.save()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--evidence',type=Path,default=ROOT/'ket-qua/na_report_evidence.json')
    parser.add_argument('--out',type=Path,default=ROOT/'ket-qua/present.pdf')
    parser.add_argument('--font-regular',type=Path)
    parser.add_argument('--font-bold',type=Path)
    args=parser.parse_args()
    regular,bold=font_path(args.font_regular),font_path(args.font_bold,True)
    if not regular or not bold:
        parser.error('Provide Vietnamese TrueType fonts with --font-regular and --font-bold')
    pdfmetrics.registerFont(TTFont('VN',str(regular)))
    pdfmetrics.registerFont(TTFont('VN-Bold',str(bold)))
    pdfmetrics.registerFontFamily('VN',normal='VN',bold='VN-Bold',italic='VN',boldItalic='VN-Bold')
    build(args.evidence,args.out)
    print('Built five slides from report evidence: '+str(args.out))


if __name__=='__main__':
    main()
