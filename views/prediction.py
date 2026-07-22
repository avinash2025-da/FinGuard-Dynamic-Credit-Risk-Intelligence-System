import streamlit as st

from views.components.prediction.input_form import show_input_form
from views.components.prediction.predictor import predict_credit_risk
from views.components.prediction.result_card import show_result
from views.components.prediction.explainability import show_explainability

from views.components.prediction.history import (
    initialize_prediction_history,
    add_prediction,
    show_prediction_history,
)
from views.components.prediction.pdf_report import generate_pdf

from views.components.ai.ai_explainer import generate_ai_analysis
from views.components.ai.ai_chat import generate_chat_response

from views.components.ai.chat_history import (
    initialize_chat,
    add_message,
    get_chat_history,
    clear_chat_history,
)


def show_prediction():

    st.title("🔮 Credit Risk Prediction")

    st.caption(
        "Predict customer loan default probability using the trained FinGuard AI model."
    )

    # Initialize chat history
    initialize_chat()
    initialize_prediction_history()
    
    # ----------------------------------------
    # Initialize Prediction Session State
    # ----------------------------------------
    
    if "customer_data" not in st.session_state:
        st.session_state.customer_data = None
    
    if "prediction_result" not in st.session_state:
        st.session_state.prediction_result = None
    
    if "ai_report" not in st.session_state:
        st.session_state.ai_report = None
    
    if "new_prediction" not in st.session_state:
        st.session_state.new_prediction = False
    
    st.divider()

    left_col, right_col = st.columns([1, 1])

    # ==========================================================
    # Customer Information
    # ==========================================================

    with left_col:

        customer_data = show_input_form()

        if customer_data is not None:

            st.session_state.customer_data = customer_data

            st.session_state.prediction_result = None

            st.session_state.ai_report = None

            clear_chat_history()

            st.session_state.new_prediction = True
    # ==========================================================
    # Prediction Result
    # ==========================================================

    with right_col:

        if st.session_state.customer_data is not None:

            with st.spinner("Analyzing customer profile..."):

                prediction, probability = predict_credit_risk(
                    st.session_state.customer_data
                )

            st.session_state.prediction_result = show_result(
                prediction,
                probability
            )
            if st.session_state.get("new_prediction", False):
                add_prediction(
                    st.session_state.customer_data,
                    st.session_state.prediction_result,
                    )
                st.session_state.new_prediction = False
            show_explainability(
                st.session_state.customer_data,
                st.session_state.prediction_result
                )

    # ==========================================================
    # AI Credit Assessment
    # ==========================================================

    if st.session_state.prediction_result is not None:

        st.divider()

        st.subheader("🤖 AI Credit Risk Analyst")

        if st.session_state.ai_report is None:

            with st.spinner("Generating professional credit assessment..."):
        
                st.session_state.ai_report = generate_ai_analysis(
                    st.session_state.customer_data,
                    st.session_state.prediction_result
                )
        
        st.markdown(st.session_state.ai_report)
        pdf = generate_pdf(
            st.session_state.customer_data,
            st.session_state.prediction_result,
            st.session_state.ai_report,
        )

        st.download_button(
            label="📄 Download Credit Assessment Report",
            data=pdf,
            file_name="FinGuard_Credit_Risk_Report.pdf",
            mime="application/pdf",
            use_container_width=True,
        )

        # ======================================================
        # AI Chat Assistant
        # ======================================================

        st.divider()

        st.subheader("💬 Ask FinGuard AI")

        st.caption(
            "Ask questions about the customer's prediction, "
            "risk factors, lending recommendation, or ways "
            "to improve the credit profile."
        )

        # -----------------------------------------------
        # Display previous conversation
        # -----------------------------------------------

        chat_history = get_chat_history()

        for message in chat_history:

            with st.chat_message(message["role"]):

                st.markdown(message["content"])

        # -----------------------------------------------
        # User Input
        # -----------------------------------------------

        user_question = st.chat_input(
            "Ask anything about this prediction..."
        )

        if user_question:

            # Save user question
            add_message(
                "user",
                user_question
            )

            with st.chat_message("user"):

                st.markdown(user_question)

            # Generate AI response

            with st.spinner("FinGuard AI is thinking..."):

                response = generate_chat_response(
                    st.session_state.customer_data,
                    st.session_state.prediction_result,
                    get_chat_history(),
                    user_question,
                )

            # Save AI response

            add_message(
                "assistant",
                response
            )

            with st.chat_message("assistant"):

                st.markdown(response)

        st.divider()

        if st.button(
            "🗑 Clear Conversation",
            use_container_width=True
        ):

            clear_chat_history()

            st.rerun()
            
        show_prediction_history()
