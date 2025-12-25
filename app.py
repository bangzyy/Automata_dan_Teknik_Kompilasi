import streamlit as st
import utils


# Antarmuka Streamlit
def main():
    # Konfigurasi halaman
    st.set_page_config(
        page_title="Proyek Automata",
        page_icon="🔀"
    )

    # Inisialisasi session state
    if len(st.session_state) == 0:
        st.session_state.disabled = True
        st.session_state.placeholder_text = ""
    
    # Callback saat regex dipilih
    def regex_input_callbk():
        if st.session_state.regex_input == "--- Pilih ---":
            st.session_state.disabled = True
        else:
            st.session_state.disabled = False
        
        if st.session_state.regex_input == utils.regex_options[1]:
            st.session_state.placeholder_text = "abaababbab"
        elif st.session_state.regex_input == utils.regex_options[2]:
            st.session_state.placeholder_text = "101110001"
        else:
            st.session_state.placeholder_text = ""  
        
        st.session_state.string_input = ""
    

    # Container UI
    title_con = st.container()
    st.divider()
    regex_to_dfa_con = st.container()
    cfg_and_pda_exp = st.expander("Tampilkan Konversi CFG dan PDA")

    # Judul dan deskripsi
    with title_con:
        st.title("Proyek Automata")
        st.markdown(
            '''
            Proyek ini merupakan aplikasi web yang mengonversi *regular expression* menjadi:
            **Deterministic Finite Automata (DFA)**, **Context-Free Grammar (CFG)**, dan 
            **Pushdown Automata (PDA)**.

            **Regular Expression yang Digunakan**
            1. `(aba+bab) (a+b)* (bab) (a+b)* (a+b+ab+ba) (a+b+aa)*`
            2. `((101 + 111 + 101) + (1+0+11)) (1 + 0 + 01)* (111 + 000 + 101) (1+0)*`
            '''
        )

    # Fitur regex ke DFA
    with regex_to_dfa_con:
        st.subheader("Konversi Regex ke DFA, CFG, dan PDA")
        st.markdown(
            '''
            1. Pilih *Regular Expression* dari daftar.
               Sistem akan mengonversinya dan menampilkan DFA.
            2. Masukkan sebuah string untuk mengecek apakah string tersebut **valid**
               berdasarkan DFA yang ditampilkan.
            '''
        )
        
        regex_input = st.selectbox(
            label="Pilih Regular Expression",
            options=utils.regex_options,
            key="regex_input",
            on_change=regex_input_callbk
        )
        
        string_input = st.text_input(
            label="Masukkan string untuk dicek validitasnya",
            key="string_input",
            disabled=st.session_state.disabled,
            placeholder=st.session_state.placeholder_text
        )
        
        validate_button = st.button(
            label="Validasi",
            disabled=st.session_state.disabled
        )
        
        # Tampilkan DFA, CFG, PDA
        if regex_input == utils.regex_options[1]:
            current_dfa = utils.dfa_1            
            st.write("**Deterministic Finite Automaton (DFA)**")
            if not string_input:
                dfa = utils.generate_dfa_visualization(current_dfa)
                st.graphviz_chart(dfa)

            with cfg_and_pda_exp:
                st.write("**Context-Free Grammar (CFG)**")
                st.markdown(utils.cfg_1)

                st.write("**Pushdown Automaton (PDA)**")
                pda = utils.generate_pda_visualization(utils.pda_1)
                st.graphviz_chart(pda)
        
        elif regex_input == utils.regex_options[2]:
            current_dfa = utils.dfa_2            
            st.write("**Deterministic Finite Automaton (DFA)**")
            if not string_input:
                dfa = utils.generate_dfa_visualization(current_dfa)
                st.graphviz_chart(dfa)

            with cfg_and_pda_exp:
                st.write("**Context-Free Grammar (CFG)**")
                st.markdown(utils.cfg_2)
                
                st.write("**Pushdown Automaton (PDA)**")
                pda = utils.generate_pda_visualization(utils.pda_2)
                st.graphviz_chart(pda)

        # Validasi string
        if validate_button or string_input:
            string_input = string_input.replace(" ", "")

            if len(string_input) == 0:
                st.error("Input kosong atau tidak valid", icon="❌")
            
            elif not all(char in current_dfa["alphabet"] for char in string_input):
                st.error(
                    f"String '{string_input}' mengandung simbol tidak valid. "
                    f"Gunakan hanya alfabet: {current_dfa['alphabet']}",
                    icon="❌"
                )
            
            else:
                st.write(f"String yang dimasukkan: `{string_input}`")
                is_valid, state_checks = utils.validate_dfa(current_dfa, string_input)
                utils.animate_dfa_validation(current_dfa, state_checks)

                if is_valid:
                    st.success(f"String '{string_input}' VALID untuk DFA.", icon="✔️")
                else:
                    st.error(f"String '{string_input}' TIDAK VALID untuk DFA.", icon="❌")


if __name__ == "__main__":
    main()
