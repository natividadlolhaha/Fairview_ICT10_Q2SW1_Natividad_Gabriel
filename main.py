from pyscript import display, document

def general_weighted_average(e):
    name = document.getElementById("name").value
    gradeandsection = document.getElementById("gradeandsection").value
    

    science = float(document.getElementById("science").value)
    math = float(document.getElementById("math").value)
    english = float(document.getElementById("english").value)
    filipino = float(document.getElementById("filipino").value)
    ict = float(document.getElementById("ict").value)
    pe = float(document.getElementById("pe").value)
    subjects = {'science', 'math', 'english', 'filipino', 'ict', 'pe'}
    units_subject = (5, 5, 5, 3, 2, 1)

    weighted_sum = (science * 5 + math * 5 + english * 5 + filipino * 3 + ict * 2 + pe * 1)
    total_units = (5 * 3) + 3 + 2 + 1
    gwa = weighted_sum / total_units

    summary = f"""
    {subjects[0]}: {science:.0f}
    {subjects[1]}: {math:.0f}
    {subjects[2]}: {english:.0f}
    {subjects[3]}: {filipino:.0f}
    {subjects[4]}: {ict:.0f}
    {subjects[5]}: {pe:.0f}
    """
    display(f'Name: {"name"}', target="student_info")
    display(summary, target='summary')
    display(f'Your general weighted average is {gwa:.2f}', target='output')
    if gwa >= 75:
        message = f"Average: {gwa} Passed"
    else:
        message = f"Average: {gwa} Failed"

    {name}
    Science: {science}
    English: {english}
    Math: {math}
    ICT: {ict}

    document.getElementById("result").innerText = message