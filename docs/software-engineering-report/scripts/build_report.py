#!/usr/bin/env python3
"""Build synchronized editable DOCX and LaTeX sources from report_content.py.

Requirements: python-docx, Pillow. Compilation is performed separately by XeLaTeX
or Tectonic. PlantUML PNGs must already exist under diagrams/.
"""
import argparse
import hashlib
import json
import math
import shutil
from pathlib import Path
from xml.sax.saxutils import escape

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt, RGBColor
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from PIL import Image

from report_content import TITLE, DATE, BASE_COMMIT, PAGES, USECASES, FR, CRC, TRACE

ROOT = Path(__file__).resolve().parents[1]
STEM = 'Go2_CAPS_Software_Engineering_Report'

def tex(s):
    repl={'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}','→':r'$\rightarrow$','≤':r'$\leq$','≥':r'$\geq$'}
    return ''.join(repl.get(c,c) for c in str(s))

def spec_rows(uc):
    return [
      ['用例与参与者',uc['id']+' '+uc['name']+'；'+uc['actor']],
      ['对应需求',uc['fr']],['前置条件',uc['pre']],['触发条件',uc['trigger']],
      ['基本流程','\n'.join(f'{i+1}. {v}' for i,v in enumerate(uc['steps']))],
      ['异常流程','\n'.join(f'{i+1}. {v}' for i,v in enumerate(uc['exceptions']))],
      ['后置条件',uc['post']],
    ]

def tex_table(title, headers, rows, widths):
    n=len(headers)
    cols='|'.join('p{'+f'{v:.4f}'+r'\dimexpr\linewidth-'+str(2*n)+r'\tabcolsep-'+str(n+1)+r'\arrayrulewidth\relax}' for v in widths)
    out=[r'\par\smallskip',r'{\centering\small '+tex(title)+r'\par}',r'\nopagebreak\smallskip',r'{\fontsize{9.2}{12.4}\selectfont',r'\setlength{\tabcolsep}{3.5pt}',r'\renewcommand{\arraystretch}{1.15}',r'\noindent\begin{tabular}{|'+cols+'|}',r'\hline']
    out.append(r'\rowcolor{gray!12} '+' & '.join(r'\textbf{'+tex(h)+'}' for h in headers)+r' \\ \hline')
    for row in rows:
      out.append(' & '.join(tex(c).replace('\n',r'\newline ') for c in row)+r' \\ \hline')
    out += [r'\end{tabular}',r'\par}',r'\smallskip']
    return '\n'.join(out)

def build_tex():
    out=[r'''% !TeX program = xelatex
% Editable LaTeX report; synchronized generator: scripts/build_report.py
\documentclass[UTF8,fontset=none,zihao=-4]{ctexart}
\usepackage[a4paper,top=21mm,bottom=20mm,left=22mm,right=22mm]{geometry}
\usepackage{fontspec,graphicx,array,tabularx,xcolor,colortbl,fancyhdr,hyperref}
\setmainfont{Times New Roman}
\setCJKmainfont{Songti SC}
\setCJKsansfont{Heiti SC}
\setCJKmonofont{PingFang SC}
\newcommand{\heiti}{\sffamily}
\hypersetup{hidelinks,pdftitle={Go2-CAPS 需求分析与架构设计报告}}
\setlength{\parindent}{2em}
\setlength{\parskip}{3pt}
\linespread{1.18}
\emergencystretch=2em
\pagestyle{fancy}
\fancyhf{}
\fancyhead[C]{\small Go2-CAPS 软件工程课程实验}
\fancyfoot[C]{\small 第\thepage 页}
\renewcommand{\headrulewidth}{0pt}
\setlength{\headheight}{14pt}
\newcommand{\pagetitle}[1]{{\heiti\fontsize{15}{19}\selectfont #1\par}\vspace{5pt}}
\newcommand{\subtopic}[1]{\par\addvspace{5pt}{\heiti\fontsize{11}{14}\selectfont #1\par}\nopagebreak}
\begin{document}
\begin{titlepage}
\centering
\vspace*{8mm}
{\heiti\fontsize{22}{30}\selectfont 河北工业大学\par}
\vspace{10mm}
{\heiti\fontsize{18}{25}\selectfont 软件工程课程实验报告\par}
\vspace{19mm}
{\heiti\fontsize{20}{29}\selectfont Go2-CAPS\par
云边协同自主巡检与智能安防系统\par}
\vspace{8mm}
{\heiti\fontsize{17}{24}\selectfont 需求分析与架构设计报告\par}
\vspace{22mm}
\renewcommand{\arraystretch}{1.8}
\begin{tabular}{rl}
专业与班级 & \rule{75mm}{0.3pt}\\
组号 & \rule{75mm}{0.3pt}\\
组长 & \rule{75mm}{0.3pt}\\
成员 & \rule{75mm}{0.3pt}\\
指导教师 & \rule{75mm}{0.3pt}\\
报告日期 & 2026 年 11 月 3 日\\
\end{tabular}
\vfill
{\small 文档版本 1.0\quad 需求与架构评审稿\par}
\end{titlepage}
\setcounter{page}{2}
''']
    for idx,page in enumerate(PAGES):
      if idx:out.append(r'\clearpage')
      out.append(r'\pagetitle{'+tex(page['title'])+'}')
      for b in page['blocks']:
        k=b['kind']
        if k=='h':out.append(r'\subtopic{'+tex(b['text'])+'}')
        elif k=='p':out.append(tex(b['text'])+'\n\n')
        elif k=='table':out.append(tex_table(b['title'],b['headers'],b['rows'],b['widths']))
        elif k=='usecase':
          u=b['data'];out.append(tex_table('表 3-'+str(int(u['id'][-2:]))+' '+u['id']+' '+u['name'],['字段','内容'],spec_rows(u),[.16,.84]))
        elif k=='figure':
          out += [r'\begin{center}',r'\includegraphics[width=\linewidth,height='+str(b['height'])+r'mm,keepaspectratio]{diagrams/'+b['stem']+'.png}',r'\par\smallskip{\small '+tex(b['caption'])+'}',r'\end{center}']
        elif k=='figrow':
          out.append(r'\begin{center}')
          for i,im in enumerate(b['items']):
            if i:out.append(r'\hfill')
            out += [r'\begin{minipage}[t]{0.48\linewidth}\centering',r'\includegraphics[width=\linewidth,height='+str(im['height'])+r'mm,keepaspectratio]{diagrams/'+im['stem']+'.png}',r'\par\smallskip{\small '+tex(im['caption'])+'}',r'\end{minipage}']
          out.append(r'\end{center}')
    out.append(r'\end{document}')
    (ROOT/(STEM+'.tex')).write_text('\n'.join(out),encoding='utf-8')

def font(run,name='Songti SC',size=10.5,bold=False):
    run.font.name='Times New Roman';run.font.size=Pt(size);run.font.bold=bold;run.font.color.rgb=RGBColor(0,0,0)
    run._element.get_or_add_rPr().get_or_add_rFonts().set(qn('w:eastAsia'),name)

def cell_border(cell):
    pr=cell._tc.get_or_add_tcPr(); borders=OxmlElement('w:tcBorders')
    for side in ['top','left','bottom','right','insideH','insideV']:
      el=OxmlElement('w:'+side);el.set(qn('w:val'),'single');el.set(qn('w:sz'),'5');el.set(qn('w:color'),'D9D9D9');borders.append(el)
    pr.append(borders)
    margins=OxmlElement('w:tcMar')
    for side in ['top','left','bottom','right']:
      el=OxmlElement('w:'+side);el.set(qn('w:w'),'35');el.set(qn('w:type'),'dxa');margins.append(el)
    pr.append(margins)

def add_table(doc,title,headers,rows,widths):
    cap=doc.add_paragraph();cap.paragraph_format.space_after=Pt(4);cap.paragraph_format.keep_with_next=True;cap.alignment=WD_ALIGN_PARAGRAPH.CENTER;font(cap.add_run(title),size=9)
    t=doc.add_table(rows=1,cols=len(headers));t.autofit=False;t.alignment=WD_TABLE_ALIGNMENT.CENTER
    for c,w in zip(t.columns,widths):c.width=Mm(166*w)
    for ri,row in enumerate([headers]+rows):
      cells=t.rows[0].cells if ri==0 else t.add_row().cells
      trpr=t.rows[-1]._tr.get_or_add_trPr();trpr.append(OxmlElement('w:cantSplit'))
      if ri==0:trpr.append(OxmlElement('w:tblHeader'))
      for ci,(c,val,w) in enumerate(zip(cells,row,widths)):
        c.width=Mm(166*w);c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER;cell_border(c)
        para=c.paragraphs[0];para.paragraph_format.space_after=Pt(0);para.paragraph_format.space_before=Pt(0);para.paragraph_format.line_spacing=1.06
        snap=OxmlElement('w:snapToGrid');snap.set(qn('w:val'),'0');para._p.get_or_add_pPr().append(snap)
        if ri==0 or (ci==0 and len(str(val))<18):para.alignment=WD_ALIGN_PARAGRAPH.CENTER
        font(para.add_run(str(val)),size=9.0 if title.startswith('表 2-1') else 9.2,bold=ri==0)
        if ri==0:
          shd=OxmlElement('w:shd');shd.set(qn('w:fill'),'ECECEC');c._tc.get_or_add_tcPr().append(shd)

def add_para(doc,text,style=None):
    para=doc.add_paragraph(style=style)
    para.paragraph_format.space_after=Pt(4)
    para.paragraph_format.line_spacing=1.18
    if not style:para.paragraph_format.first_line_indent=Mm(7.4)
    font(para.add_run(text),name='Heiti SC' if style else 'Songti SC',size=11 if style else 10.5,bold=bool(style))
    return para

def build_docx():
    doc=Document();s=doc.sections[0]
    s.page_width=Mm(210);s.page_height=Mm(297)
    s.top_margin=Mm(21);s.bottom_margin=Mm(20);s.left_margin=Mm(22);s.right_margin=Mm(22)
    s.header_distance=Mm(9);s.footer_distance=Mm(10);s.different_first_page_header_footer=True
    for e in list(s._sectPr):
      if e.tag==qn('w:docGrid'):s._sectPr.remove(e)
    for name in ['Normal','Title','Heading 1','Heading 2']:
      st=doc.styles[name];st.font.color.rgb=RGBColor(0,0,0);st.font.name='Times New Roman';st._element.get_or_add_rPr().get_or_add_rFonts().set(qn('w:eastAsia'),'Heiti SC' if name!='Normal' else 'Songti SC')
      st.paragraph_format.space_before=Pt(4);st.paragraph_format.space_after=Pt(4)
      for e in list(st._element.iter(qn('w:pBdr'))):e.getparent().remove(e)
    doc.styles['Normal'].font.size=Pt(10.5)
    for name in ['Heading 1','Heading 2']:doc.styles[name].paragraph_format.keep_with_next=True
    hp=s.header.paragraphs[0];hp.alignment=WD_ALIGN_PARAGRAPH.CENTER;font(hp.add_run('Go2-CAPS 软件工程课程实验'),size=9)
    foot=s.footer.paragraphs[0];foot.alignment=WD_ALIGN_PARAGRAPH.CENTER
    font(foot.add_run('第 '),size=9);r=foot.add_run();fld=OxmlElement('w:fldSimple');fld.set(qn('w:instr'),'PAGE');r._r.addnext(fld);font(foot.add_run(' 页'),size=9)
    def center(text,size,space=5,style=None):
      p=doc.add_paragraph(style=style);p.alignment=WD_ALIGN_PARAGRAPH.CENTER;p.paragraph_format.space_before=Pt(space);p.paragraph_format.space_after=Pt(0);font(p.add_run(text),'Heiti SC',size,True);return p
    center('河北工业大学',22,20)
    center('软件工程课程实验报告',18,25)
    center('Go2-CAPS',23,48,style='Title')
    center('云边协同自主巡检与智能安防系统',19,6)
    center('需求分析与架构设计报告',17,16)
    center('专业与班级  __________________________',12,60)
    for label in ['组号','组长','成员','指导教师']:center(label+'  __________________________',12,14)
    center('报告日期  2026 年 11 月 3 日',12,18)
    center('文档版本 1.0   需求与架构评审稿',10,35)
    for page in PAGES:
      t=doc.add_paragraph(style='Heading 1');t.paragraph_format.page_break_before=True;font(t.add_run(page['title']),'Heiti SC',15,True)
      for b in page['blocks']:
        if b['kind']=='h':add_para(doc,b['text'],'Heading 2')
        elif b['kind']=='p':add_para(doc,b['text'])
        elif b['kind']=='table':add_table(doc,b['title'],b['headers'],b['rows'],b['widths'])
        elif b['kind']=='usecase':
          u=b['data'];add_table(doc,'表 3-'+str(int(u['id'][-2:]))+' '+u['id']+' '+u['name'],['字段','内容'],spec_rows(u),[.16,.84])
        elif b['kind']=='figure':
          im=ROOT/'diagrams'/(b['stem']+'.png')
          with Image.open(im) as image:w,h=image.size
          mmw=min(166,b['height']*w/h)
          para=doc.add_paragraph();para.alignment=WD_ALIGN_PARAGRAPH.CENTER;para.paragraph_format.keep_with_next=True;para.paragraph_format.space_after=Pt(2)
          para.add_run().add_picture(str(im),width=Mm(mmw))
          cap=doc.add_paragraph();cap.alignment=WD_ALIGN_PARAGRAPH.CENTER;cap.paragraph_format.space_after=Pt(5);font(cap.add_run(b['caption']),size=9)
        elif b['kind']=='figrow':
          pair=doc.add_table(rows=1,cols=2);pair.autofit=False;pair.alignment=WD_TABLE_ALIGNMENT.CENTER
          trpr=pair.rows[0]._tr.get_or_add_trPr();trpr.append(OxmlElement('w:cantSplit'))
          for i,im in enumerate(b['items']):
            cell=pair.rows[0].cells[i];cell.width=Mm(83)
            row=cell.paragraphs[0];row.alignment=WD_ALIGN_PARAGRAPH.CENTER;row.paragraph_format.keep_with_next=True
            imagepath=ROOT/'diagrams'/(im['stem']+'.png')
            with Image.open(imagepath) as image:w,h=image.size
            row.add_run().add_picture(str(imagepath),width=Mm(min(77,im['height']*w/h)))
            cap=cell.add_paragraph();cap.alignment=WD_ALIGN_PARAGRAPH.CENTER;font(cap.add_run(im['caption']),size=9)
    doc.core_properties.title=TITLE;doc.core_properties.subject='软件工程课程需求分析与架构设计';doc.core_properties.author='课程项目小组'
    doc.save(ROOT/(STEM+'.docx'))

def validate():
    missing=[b['stem'] for page in PAGES for b in page['blocks'] if b['kind']=='figure' and not (ROOT/'diagrams'/(b['stem']+'.png')).exists()]
    if missing:raise RuntimeError('Missing diagrams: '+str(missing))
    assert len(USECASES)==6 and len(CRC)>=8
    ids={r[0] for r in FR};assert {r[0] for r in TRACE}==ids
    assert len(list((ROOT/'diagrams').glob('*.puml')))==12
    return {'source_baseline':BASE_COMMIT,'report_content_pages':len(PAGES),'functional_requirements':len(FR),'nonfunctional_requirements':8,'detailed_usecases':len(USECASES),'crc_classes':len(CRC),'plantuml_diagrams':12,'coverage':'FR identifiers structurally covered; no software test execution claimed'}

if __name__=='__main__':
    args=argparse.ArgumentParser();args.add_argument('--check',action='store_true');opts=args.parse_args()
    result=validate()
    if not opts.check:build_tex();build_docx()
    print(json.dumps(result,ensure_ascii=False,indent=2))
