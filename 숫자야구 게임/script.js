const input_fields = document.querySelectorAll('.input-field')
const submit_button = document.querySelector('.submit-button')
const attempts_text = document.querySelector('#attempts')
const results_box = document.querySelector('#results')
const result_img = document.querySelector('#game-result-img')

let answer = []
let attempts = 9

// 게임을 처음 상태로 만든다
function init_game(){
    attempts = 9
    attempts_text.textContent = attempts
    answer = make_answer()
    results_box.innerHTML = ''
    results_box.style.width = '100%'
    clear_inputs()
}

// 0~9 중 서로 겹치지 않는 숫자 3개를 뽑는다
function make_answer(){
    const numbers = []
    while(numbers.length < 3){
        const random_number = Math.floor(Math.random() * 10)
        if(!numbers.includes(random_number)){
            numbers.push(random_number)
        }
    }
    return numbers
}

// 입력칸을 모두 비우고 첫 번째 칸에 커서를 둔다
function clear_inputs(){
    input_fields.forEach(function(input){
        input.value = ''
    })
    input_fields[0].focus()
}

// 입력한 숫자와 정답을 비교해 스트라이크와 볼을 센다
function get_score(numbers){
    let strike = 0
    let ball = 0
    for(let i = 0; i < 3; i++){
        if(numbers[i] === answer[i]){
            strike++
        }else if(answer.includes(numbers[i])){
            ball++
        }
    }
    return { strike: strike, ball: ball }
}

// 결과창 맨 아래에 이번 결과 한 줄을 추가한다
function show_result(numbers, score){
    let score_html = ''
    if(score.strike === 0 && score.ball === 0){
        score_html = '<span class="num-result out">O</span>'
    }else{
        score_html = `${score.strike} <span class="num-result strike">S</span> ${score.ball} <span class="num-result ball">B</span>`
    }

    const row = document.createElement('div')
    row.className = 'check-result'
    row.style.justifyContent = 'space-between'
    row.innerHTML = `
        <div class="left">${numbers.join(' ')}</div>
        <div>:</div>
        <div class="right">${score_html}</div>
    `
    row.querySelector('.left').style.marginLeft = '0'
    row.querySelector('.right').style.marginRight = '0'
    results_box.appendChild(row)
}

// 승리나 패배로 게임이 끝났는지 확인한다
function check_game_end(strike){
    if(strike === 3){
        end_game('./success.png')
    }else if(attempts === 0){
        end_game('./fail.png')
    }
}

// 결과 이미지를 보여주고 버튼을 끈다
function end_game(img_src){
    result_img.src = img_src
    submit_button.disabled = true
}

// 확인하기 버튼을 누르면 실행된다
function check_numbers(){
    const values = Array.from(input_fields).map(function(input){
        return input.value
    })
    const is_valid = values.every(function(value){
        return /^[0-9]$/.test(value)
    })
    if(!is_valid){
        clear_inputs()
        return
    }

    const numbers = values.map(Number)
    const score = get_score(numbers)

    attempts--
    attempts_text.textContent = attempts

    show_result(numbers, score)
    clear_inputs()
    check_game_end(score.strike)
}

init_game()
