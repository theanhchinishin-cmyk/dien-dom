# Đợt sửa 5, phần dạy học (theo hai học sinh thử: Minh lớp 7 chưa biết gì, Lan lớp 8 học chưa vững).
#  - Lời Đóm, nhiệm vụ, gợi ý, sổ tay viết lại: giải thích từ khó bằng ví dụ đời thường, gợi ý dẫn dắt thay vì đọc đáp án,
#    bỏ toạ độ (bảng không có số) thay bằng mốc nhìn thấy được.
#  - Lời báo lỗi có thêm "vì sao" và "sửa thế nào".
#  - Hộp pin: nhãn "+" / "−" ở hai đầu dây ra (event tạo chữ cạnh hộp).
#  - Gợi ý mức 3 khoanh ô lâu hơn (6 giây).
import json

P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
X = d['externalEvents'][0]['events']
G = {g.get('name'): g for g in X if g.get('name')}
LV = [l for l in d['layouts'] if l['name'].startswith('Level')]


def I(t, *ps):
    return {'type': {'value': t}, 'parameters': list(ps)}


def EV(cond=(), act=(), sub=()):
    return {'type': 'BuiltinCommonInstructions::Standard', 'conditions': list(cond), 'actions': list(act), 'events': list(sub)}


def CM(t):
    return {'type': 'BuiltinCommonInstructions::Comment', 'color': {'b': 196, 'g': 243, 'r': 255, 'textB': 0, 'textG': 0, 'textR': 0}, 'comment': t}


def tim(evs, pred):
    out = []
    for e in evs:
        if pred(e): out.append(e)
        out += tim(e.get('events', []), pred)
    return out


dl = [v for v in d['variables'] if v['name'] == 'DuLieuLevel'][0]
M = {c['name']: {x['name']: x for x in c['children']} for c in dl['children']}


def dat(man, **kv):
    for k, v in kv.items():
        M[man][k]['value'] = v


dat('L1',
    MoDau='Bão làm cả làng mất điện! Kéo thứ làm đèn sáng được từ khay vào ô nét đứt. Kéo lên mà vật nằm sai hướng thì chạm nhanh vào nó để xoay.',
    GoiY1='Đèn cần một thứ cấp điện cho nó, gọi là nguồn điện. Trong khay, thứ nào cấp điện được?',
    GoiY2='Điện thoại cũng đang cần sạc nên không cấp điện được. Pin mới là nguồn điện.',
    GoiY3='Kéo Pin vào ô nét đứt. Nếu pin nằm ngang, chạm nhanh vào pin để nó đứng dọc, chạm vào hai đầu dây.',
    SoTayNoiDung='Nguồn điện (như pin) đẩy dòng điện chạy trong dây. Pin có hai đầu: cực dương (+) và cực âm (−). Dòng điện là dòng các hạt mang điện chạy có hướng trong dây dẫn.')
dat('L2',
    GoiY1='Mỗi ngăn có in dấu + ở một đầu. Nhìn kĩ từng ngăn nhé.',
    GoiY2='Đầu + của viên pin (màu xanh, có dấu +) phải nằm ở đúng đầu có dấu + của ngăn.',
    GoiY3='Ba pin nối đuôi nhau: + của pin này chạm − của pin kia, nên chúng quay xen kẽ. Ngăn 1 có + bên phải, vậy ngăn 2 quay thế nào?',
    SoTayNoiDung='Ba pin nối tiếp (nối đuôi nhau): cực + của pin này chạm cực − của pin kia, nên chúng nằm xen kẽ. Mỗi pin 1,5 V, ba pin cộng lại 4,5 V. Lắp ngược một viên là mạch yếu hẳn hoặc không chạy.')
dat('L3',
    GoiY1='Chỗ đứt cần một vật cho dòng điện chạy qua, gọi là vật dẫn điện.',
    GoiY2='Kim loại (sắt, inox, đồng) dẫn điện. Nhựa, cao su, gỗ khô thì không. Dây cao su tuy màu vàng nhưng không phải dây điện!',
    GoiY3='Thử thìa inox (thìa ăn cơm sáng bóng) hoặc đinh sắt.',
    SoTayNoiDung='Vật dẫn điện cho dòng điện chạy qua, ví dụ sắt, inox (loại thép không gỉ làm thìa), đồng. Vật cách điện không cho dòng điện chạy qua, ví dụ nhựa, cao su, gỗ khô. Vỏ dây điện làm bằng nhựa để ta cầm không bị giật.')
dat('L4',
    MoDau='Đèn LED này kén lắm, nối sai cực là nó không chịu sáng. Hộp pin có hai đầu dây ra: đầu trên là cực +, đầu dưới là cực −.',
    GoiY1='Đèn LED có hai đầu, ghi dấu ⊕ và ⊖ nhỏ. Tìm đầu ⊕ trước.',
    GoiY2='Lần theo dây từ đầu + của hộp pin (dây phía trên): dây này phải đi tới đầu ⊕ của đèn. Dây phía dưới đi tới ⊖.',
    GoiY3='Nhìn các ô đang có viền vàng: đó là đường dây đúng (hiện trong 6 giây).',
    SoTayNoiDung='Người ta quy ước: dòng điện chạy ra từ cực + của nguồn, đi theo dây qua các thiết bị, rồi về cực −. Đèn LED chỉ cho dòng điện đi một chiều: vào đầu ⊕, ra đầu ⊖.')
dat('L5',
    MoDau='Tớ muốn tự bật tắt đèn như nhà người ta. Lắp công tắc vào đường dây nhé! Chạm nhanh vào công tắc là bật / tắt nó.',
    GoiY1='Công tắc phải nằm ngay trên đường dây thì mới ngắt được dòng điện.',
    GoiY2='Lần này đầu ⊕ của LED ở phía khác lần trước. Lần theo dây từ cực + (dây phía trên của hộp pin) xem nó tới đầu nào của đèn.',
    GoiY3='Nhìn các ô đang có viền vàng: đó là đường dây đúng (hiện trong 6 giây).',
    SoTayNoiDung='Công tắc dùng để đóng hoặc ngắt mạch. Công tắc đóng (bật): hai đầu chạm nhau, mạch kín, đèn sáng. Công tắc mở (tắt): hai đầu hở, mạch hở, đèn tắt. Đèn LED chỉ sáng theo một chiều; bóng đèn thường sáng cả hai chiều.')
dat('L6',
    MoDau='Thợ điện không vẽ hình pin thật lên giấy mà vẽ một kí hiệu đơn giản, như biển báo giao thông. Cậu nối dây cho đèn sáng, rồi xem hộp pin trên bản vẽ trông thế nào nhé!',
    GoiY1='Đường dây phía dưới bị đứt ba ô.',
    GoiY2='Ô đầu tiên dây đang đi xuống rồi phải rẽ sang phải, nên cần một dây góc.',
    GoiY3='Ô ngay dưới đoạn dây đang đi xuống: dây góc (nối lên trên và sang phải). Hai ô tiếp theo bên phải: dây thẳng.',
    SoTayNoiDung='Trên sơ đồ, cả bộ pin vẽ bằng hai vạch song song: vạch dài là cực +, vạch ngắn là cực −. Sơ đồ dùng kí hiệu cho nhanh và ai nhìn cũng hiểu giống nhau.')
dat('L7',
    NhiemVu='Lắp bóng đèn cho mạch kín, rồi bật công tắc (còn gọi là đóng công tắc).',
    MoDau='Trên bản vẽ không có bóng đèn tròn tròn đâu. Cậu lắp đèn vào chỗ trống thử xem nó thành hình gì!',
    GoiY1='Còn một ô trống ở hàng trên (giữa hai đoạn dây) và hai ô trống ở hàng dưới cùng.',
    GoiY2='Công tắc đang mở (hở ra). Chạm vào nó để đóng lại: đóng công tắc = bật đèn.',
    GoiY3='Bóng đèn đặt vào ô trống hàng trên. Hai dây thẳng lấp hai ô trống hàng dưới.')
dat('L8',
    GoiY1='Dây bên trái đang đi xuống. Nó cần rẽ để chạy dọc hàng dưới cùng.',
    GoiY2='Công tắc đặt vào một trong ba ô thẳng ở hàng dưới cùng.',
    GoiY3='Ô dưới cùng bên trái: dây góc (nối lên trên và sang phải). Ba ô tiếp theo: dây thẳng, một ô trong đó là công tắc.',
    SoTayNoiDung='Công tắc mở vẽ thanh gạch chéo hở ra (đèn tắt). Công tắc đóng vẽ thanh nằm sát, nối liền mạch (đèn sáng).')
dat('L9',
    NhiemVu='Tự lắp cả mạch: nguồn, đèn, công tắc và dây, thành một vòng kín. Dây có hạn, tính trước nhé.',
    GoiY1='Mạch kín là một vòng khép lại, như khung ảnh. Khung có 4 góc, nên cần đủ 4 dây góc.',
    GoiY2='Xếp một khung chữ nhật vòng qua giữa các ổ khóa: 4 góc là dây góc; trên các cạnh còn lại đặt nguồn, đèn, công tắc và 3 dây thẳng.',
    GoiY3='Mình khoanh mờ 10 ô của một lời giải mẫu trong 6 giây.')
dat('L10',
    MoDau='Đêm qua có đứa nghịch phá mạch nhà tớ! Cậu làm thám tử nhé. Muốn gỡ vật sai ra: bấm cái kìm ở góc phải khay, rồi bấm vào vật đó.')
dat('L11',
    MoDau='Bác trưởng trạm muốn biết dòng điện qua đèn mạnh hay yếu. Ampe kế là đồng hồ đo việc đó. Nó phải nằm ngay trên đường dây để dòng điện chạy xuyên qua nó.',
    GoiY1='Dòng điện chạy ra từ cực + (vạch dài) của nguồn. Lần theo dây như đi theo mũi tên, xem nó đi qua ô trống theo chiều nào.',
    GoiY2='Dòng điện đi qua ô trống từ dưới lên. Dòng điện phải đi vào đầu + của ampe kế (chấm đỏ có dấu +).',
    GoiY3='Xoay ampe kế cho đầu + (chấm đỏ) ở phía dưới.',
    SoTayNoiDung='Ampe kế đo cường độ dòng điện (điện chạy mạnh hay yếu), đơn vị ampe (A). Ampe kế mắc nối tiếp: nằm ngay trên đường dây, dòng điện chạy xuyên qua nó. Dòng điện đi vào chốt + (đỏ) và ra chốt − (xanh).')
dat('L12',
    MoDau='Lần này nguồn quay đầu: cực + (vạch dài) ở phía dưới. Lần theo dòng điện cho kĩ trước khi lắp nhé.',
    GoiY1='Cực + của nguồn ở dưới, nên dòng điện chạy ra từ đoạn dây phía dưới.',
    GoiY2='Hàng dưới cùng có ổ khóa chặn, dây phải vòng lên hàng ngay trên rồi mới đi sang phải.',
    GoiY3='Ampe kế đặt trên đoạn đi ngang, đầu + (đỏ) quay về phía dòng điện tới (bên trái).')
dat('L13',
    MoDau='Vôn kế đo "sức đẩy" của điện ở hai đầu bóng đèn (gọi là hiệu điện thế). Nó không nằm trên đường chính mà nằm trên một đường vòng riêng, nối vào hai đầu đèn.',
    GoiY1='Mạch chính còn hở một ô. Nối nó bằng dây thôi.',
    GoiY2='Phía trên đèn có một đường vòng nối hai chỗ rẽ ở hai bên đèn. Vôn kế đặt trên đường vòng đó (mắc song song với đèn).',
    GoiY3='Dòng điện đi vào đầu + (đỏ) của vôn kế: quay đầu + về phía chỗ rẽ gần cực + của nguồn hơn (bên trái).',
    SoTayNoiDung='Vôn kế đo hiệu điện thế ("sức đẩy" của điện giữa hai điểm), đơn vị vôn (V). Vôn kế mắc song song: nối vào hai đầu đèn bằng một đường vòng riêng. Ba pin 1,5 V nối tiếp cho 4,5 V.')
dat('L14',
    MoDau='Trạm đo cần cả hai đồng hồ chạy cùng lúc. Ampe kế (vòng tròn chữ A) lắp rồi, còn vôn kế!',
    GoiY1='Hàng trên cùng còn hở hai ô.',
    GoiY2='Dòng điện vào đèn từ dưới lên, nên chỗ rẽ phía dưới gần cực + hơn.',
    GoiY3='Vôn kế đặt ở cột ngoài cùng bên phải, giữa hai chỗ rẽ, đầu + (đỏ) quay xuống dưới.')
dat('L15',
    GoiY1='Ampe kế nằm trên đường dây chính (dòng điện chạy xuyên qua). Vôn kế nằm trên đường vòng nối hai đầu đèn.',
    GoiY2='Đầu + của đồng hồ luôn quay về phía dòng điện đi tới. Ở hàng dưới, dòng điện đi từ phải sang trái.',
    SoTayNoiDung='Công tắc mở thì mạch hở, không có dòng điện: ampe kế chỉ 0 A, vôn kế ở hai đầu đèn cũng chỉ 0 V. Trong mạch nối tiếp, dòng điện như nhau ở mọi chỗ: ampe kế đặt trước hay sau đèn đều chỉ cùng một số.')


# ---------- Lời báo lỗi: thêm "vì sao" và "sửa thế nào" ----------
def thay_chu(cu, moi):
    n = 0
    for e in tim(X, lambda e: True):
        for a in e.get('actions', []):
            for k, p in enumerate(a['parameters']):
                if cu in p:
                    a['parameters'][k] = p.replace(cu, moi); n += 1
    assert n, cu
    return n


thay_chu('" là vật cách điện, dòng điện không chạy qua được."', '" là vật cách điện, dòng điện không chạy qua được nên mạch vẫn hở. Thử một vật bằng kim loại xem."')
thay_chu('"Có đoạn dây nối thẳng hai cực nguồn hoặc hai đầu đèn, dòng điện đi tắt không qua đèn. Đó là chập mạch (đoản mạch), dây nóng lên rất nguy hiểm!"',
         '"Ối, có đoạn dây nối tắt qua đèn: dòng điện đi đường tắt, không qua đèn. Đó là chập mạch, dây nóng lên rất nguy hiểm! Đường vòng đó cần một đồng hồ hoặc vật khác, không phải dây trần."')
thay_chu('"Đèn LED chỉ sáng khi đầu + của nó nối về cực + của pin."', '"Đèn LED chỉ cho dòng điện đi vào đầu ⊕. Bây giờ dòng điện đang đi vào đầu ⊖ nên đèn không sáng. Lần theo dây từ cực + của pin nhé."')
thay_chu('" bị ngược. Dấu + của pin phải trùng dấu + trên hộp."', '" bị ngược nên nó đẩy dòng điện ngược lại. Đầu + của pin phải nằm đúng đầu có dấu + của ngăn."')
thay_chu('"Ampe kế không được mắc song song với đèn. Ampe kế phải nằm nối tiếp trên đường dây chính."',
         '"Ampe kế đang nằm trên đường vòng bên cạnh đèn. Dòng điện sẽ đi tắt qua nó, có thể làm hỏng đồng hồ. Ampe kế phải nằm ngay trên đường dây chính để dòng điện chạy xuyên qua."')
thay_chu('"Vôn kế đang mắc nối tiếp nên đèn không sáng. Vôn kế phải mắc song song với bóng đèn."',
         '"Vôn kế gần như chặn dòng điện, nên đặt trên đường chính thì đèn không sáng. Hãy đặt vôn kế trên đường vòng nối hai đầu đèn."')
thay_chu('"Đồng hồ bị mắc ngược, kim quay ngược rồi. Chốt + phải nối về phía cực + của nguồn."',
         '"Đồng hồ bị mắc ngược, kim quay ngược rồi. Dòng điện phải đi vào đầu + (chấm đỏ): quay đầu + về phía dòng điện đi tới."')
thay_chu('"Đèn sáng rồi, nhưng nhiệm vụ là đo cường độ dòng điện. Lắp ampe kế vào mạch nhé."',
         '"Đèn sáng rồi, nhưng muốn đo dòng điện thì dòng điện phải chạy xuyên qua ampe kế. Thay một đoạn dây trên đường chính bằng ampe kế nhé."')
thay_chu('"Vôn kế chưa nối vào hai đầu bóng đèn."', '"Đèn sáng rồi, nhưng vôn kế chưa nối vào hai đầu bóng đèn. Đặt nó trên đường vòng bên cạnh đèn nhé."')
thay_chu('"Công tắc đang tắt. Bấm vào công tắc để đóng mạch."', '"Công tắc đang mở (hở ra) nên mạch hở. Chạm vào công tắc để đóng nó lại."')

# ---------- Gợi ý mức 3 khoanh ô 6 giây ----------
for e in tim(X, lambda e: any(c['type']['value'] == 'CompareObjectTimer' and c['parameters'][:2] == ['VienGoiY', '"song"'] for c in e.get('conditions', []))):
    for c in e['conditions']:
        if c['type']['value'] == 'CompareObjectTimer': c['parameters'][3] = '6'
for e in tim(X, lambda e: e['type'].endswith('Comment')):
    e['comment'] = e['comment'].replace('trong 3 giây', 'trong 6 giây').replace('xóa viền gợi ý sau 3 giây', 'xóa viền gợi ý sau 6 giây')

# ---------- Nhãn + / − ở hai đầu dây ra của hộp pin (màn 2–6) ----------
for l in LV:
    ob = {o['name']: o for o in l['objects']}
    if 'TxtCucHop' not in ob:
        t = json.loads(json.dumps(ob['TxtSoDo']))
        t['name'] = 'TxtCucHop'
        t['content'].update({'characterSize': 26, 'color': '255;197;49', 'bold': True, 'isOutlineEnabled': True, 'outlineColor': '20;22;60', 'outlineThickness': 5})
        t['characterSize'] = 22
        l['objects'].append(t)
        l['objectsFolderStructure']['children'].append({'objectName': 'TxtCucHop'})
kt = G['Khởi tạo']['events'][1]['events']
kt.append(CM('Màn có hộp pin: ghi rõ "+" ở đầu dây ra phía trên (ngăn 1) và "−" ở đầu dây ra phía dưới (ngăn 3), để biết cực của cả hộp.'))
# Hai event con riêng: Create trong cùng một event sẽ chọn cả hai nhãn, lệnh đổi chữ sau ghi đè chữ "+".
kt.append(EV([I('NumberVariable', 'CoHopPin', '=', '1')], [],
             [EV([], [I('Create', '', 'TxtCucHop', '244', '168', ''), I('TextObject::String', 'TxtCucHop', '=', '"+"'), I('SetZOrder', 'TxtCucHop', '=', '8')]),
              EV([], [I('Create', '', 'TxtCucHop', '244', '360', ''), I('TextObject::String', 'TxtCucHop', '=', '"−"'), I('SetZOrder', 'TxtCucHop', '=', '8')])]))
# Hộp pin đổi sang kí hiệu (màn 6) thì xoá nhãn.
for e in tim(G['Biến thành kí hiệu']['events'], lambda e: any(a['type']['value'] == 'SetAnimationName' and a['parameters'][0] == 'HopPin' for a in e.get('actions', []))):
    e['actions'].append(I('Delete', 'TxtCucHop', ''))

json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong dạy học')
