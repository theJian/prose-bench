package com.saif.tcp.client;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;
import java.net.SocketTimeoutException;
import java.util.Scanner;

/**
 * Runs one console echo session with {@link com.saif.tcp.server.Main the server} on
 * {@code localhost:5000}. Start the server first. The client sends a console line
 * over the socket, then waits for and prints its echo before reading the next line.
 * If the server closes its output before sending a reply, the client prints
 * {@code null} and prompts for the next line.
 *
 * <p>Use lowercase {@code exit} as the final line, including when redirecting input.
 * The client sends it and ends the session without waiting for an echo. A five-second
 * socket read timeout also ends the session.
 */
public class Main {

    public static void main(String[] args) {
        Scanner console = new Scanner(System.in);
        try (Socket socket = new Socket("localhost", 5000)) {
            socket.setSoTimeout(5000);
            BufferedReader replies = new BufferedReader(new InputStreamReader(socket.getInputStream()));
            PrintWriter requests = new PrintWriter(socket.getOutputStream(), true);
            String consoleLine;
            do {
                System.out.println("Enter string: ");
                consoleLine = console.nextLine();
                requests.println(consoleLine);
                if (!consoleLine.toLowerCase().equals("exit")) {
                    String reply = replies.readLine();
                    System.out.println(reply);
                }
            } while (!consoleLine.toLowerCase().equals("exit"));

        } catch (SocketTimeoutException s) {
            System.out.println("The socket timed out");
        } catch (IOException e) {
            System.out.println("Client Error: " + e.getMessage());
        }
    }
}
