def calculate_tip(bill, tip_percent,people):
    tip=bill*tip_percent/100
    total=bill+tip
    per_person=total/people
    return tip, total, per_person

def main():
    print ('---Tip Calculator---')
    bill= float(input('Bill amount: $'))
    tip_percent= float(input('Tip Percent'))
    people= int(input('How many people want to split'))

    tip,total,per_person=calculate_tip(bill,tip_percent,people)

    print()
    print(f'Tip:${tip:.2f}')
    print(f'total:   ${total:.2f}')
    print(f'Per person: ${per_person:.2f}')

main()

